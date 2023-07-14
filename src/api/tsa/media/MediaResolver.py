# -*- coding: utf-8 -*-
import logging
import os
from os.path import exists, getsize
from abc import ABC, abstractmethod
import requests
from search_api.models import Shorts


class AbstractMediaResolver(ABC):
    """
    Find media based on catalogue number.
    """
    @abstractmethod
    def resolve(result):
        """Abstract class method"""
        raise NotImplementedError

    def _collectionPath(result):
        """ Maps collection names in main table to paths in /wavdata"""

        collections = {
            'FAB': 'recordings_Faber', 'FRA': 'recordings_Franke',
            'J_Orn': 'recordings_J_Orn', 'ROS': 'soundscapes',
            'SUB': 'recordings_Schubert', 'SSC': 'soundscapes',
            'TAP': 'tapes', 'TSA': 'recordings',
            'vibro': 'recordings_vibro', 'VN': 'recordings_Vietnam',
            'SP': 'recordings_Schellack/accessCopies'
        }
        # put together the path to the file
        if result.collection is None:
            # there are a few (currently 3) recordings without a collection
            collection = 'TSA'
        elif result.collection not in collections.keys():
            raise Exception('Unknown Collection %s' % collection)
        else:
            collection = collections[result.collection]
        return collection


class TapeLabelResolver(AbstractMediaResolver):
    """Get file path to tape label pdf file"""
    PATH = "/wavdata/tapes/Bandzettel/"

    def resolve(result):
        """
        Put the filename together (change this)
        Check if the file exists.
        return full_path, download_filename, download_length
        or None,None,None if the file doesn't exist'
        """

        tape_id = result.tape_identifier
        tape_nr = result.tape_number
        download_filename = "%s%s.pdf" % (tape_id, str(tape_nr).rjust(4, '0'))
        full_path = "%s%s" % (TapeLabelResolver.PATH, download_filename)

        # check that the file exists on the server
        if not exists(full_path):
            return None, None, None
        else:
            download_length = getsize(full_path)
            return full_path, download_filename, download_length


class FileResolver(AbstractMediaResolver):
    """
    Get the file path to the full-size media files on the server,
    for download through a view.
    Check view permissions in the view first.
    see search_api/tsa/view/download.py
    """
    def resolve(result):
        """
        Put the filename together (change this)
        Check if the file exists.
        return full_path, download_filename, download_length
        """
        recording = result[0]
        collection = AbstractMediaResolver._collectionPath(recording)
        filepath = recording.filepath

        if not recording.filename:
            return None, None, None

        # this is the path as mounted in the container
        # extensions are case-sensitive on Linux, and both .wav and .WAV may exist on the server
        download_filename1 = '%s.wav' % recording.filename.strip()
        full_path1 = '/wavdata/%s/%s/%s' % (
                        collection, filepath, download_filename1
                    )
        download_filename2 = '%s.WAV' % recording.filename.strip()
        full_path2 = '/wavdata/%s/%s/%s' % (
                        collection, filepath, download_filename2
                    )
        # check that the file exists on the server
        if exists(full_path1):
            download_length = getsize(full_path1)
            return full_path1, download_filename1, download_length
        elif exists(full_path2):
            download_length = getsize(full_path2)
            return full_path2, download_filename2, download_length
        else:
            return None, None, None


class LocalShortResolver(AbstractMediaResolver):

    def resolve(result):
        """
        Return absolute URL to local file of short MP3 version.

        result: Django model object, as in tsa_data.main
        return: String URL to local MP3 file
        """
        if not result.filename:
            return None

        full_path = None
        download_filename = None
        download_length = None
        if Shorts.objects.using('data').filter(filename=result.filename).exists():
            # attempt to find path to short MP3 in shorts table
            # the shorts table contains the irregular paths to short files
            # note that filename is used, not unique_identifier, as unique_identifier is missing in many rows
            short = Shorts.objects.using('data').get(filename=result.filename)
            collection = AbstractMediaResolver._collectionPath(result)
            full_path = '/wavdata/%s/%s/%s' % (
                            collection, result.filepath, short.short_mp3
                        )
            download_filename = short.short_mp3
        else:
            # if no corresponding path in shorts table, attempt standard path
            # MP3 folder SHORTS is set in .env
            # and is mounted in docker-compose.yml at /recordings
            download_filename = '%s_short.mp3' % result.filename
            full_path = '/recordings/%s' % download_filename

        logging.info(full_path)
        # check if local file exists
        if not full_path or not exists(full_path):
            return None
        else:
            download_length = getsize(full_path)
            return full_path, download_filename, download_length


class LocalWavShortResolver(AbstractMediaResolver):

    def resolve(result):
        """
        Return absolute URL to local file of short WAV version.

        result: Django model object, as in tsa_data.main
        return: String URL to local WAV file
        """
        if not result.filename:
            return None

        full_path = None
        download_filename = None
        download_length = None
        if Shorts.objects.using('data').filter(filename=result.filename).exists():
            # attempt to find path to short WAV in shorts table
            # the shorts table contains the irregular paths to short files
            short = Shorts.objects.using('data').get(filename=result.filename)
            if hasattr(short, "path_to_wav"):
                collection = AbstractMediaResolver._collectionPath(result)
                full_path = '/wavdata/%s/%s/%s' % (
                                collection, result.filepath, short.path_to_wav
                            )
                download_filename = short.path_to_wav
                #short_file = os.path.join(short.path_to_wav, short.wav_short)

        else:
            # the shorts table does not give a unequivocal path in this case, skip
            pass

        # check if local file exists
        if not full_path or not exists(full_path):
            return None
        else:
            download_length = getsize(full_path)
            return full_path, download_filename, download_length


class PortalShortResolver(AbstractMediaResolver):
    """
    EXPERIMENTAL
    Don't use in production
    Commented-out in src/api/tsa/query/AbstractQuery._set_short_mp3(q_set)

    Use the portal API to get the URL of the short MP3 in the media portal.

    see: https://code.naturkundemuseum.berlin/Alvaro.Ortiz/tsa_notebooks/-/blob/main/notebooks/MfN-Media-Portal.ipynb
    """
    # the portal API endpoint
    ENDPOINT_URL = 'https://portal.museumfuernaturkunde.berlin/api/v1/graph/'

    # query template for the portal API
    QUERY = """
    query search($q: String, $filters: dsQueryFilters, $pagination: dsPagination) {
        dsSearch(q: $q, filters: $filters, pagination: $pagination) {
            count
            documents {
                key
                title
                description
                attribution {
                    authors
                    license
                }
                tags
                features {
                    events {
                        when {
                            dateTime
                        }
                        where {
                            place
                            coords
                        }
                    }
                }
                versions {
                    name
                    absolute_url
                    metadata {
                        mimetype
                    }
                }
            }
        }
    }
    """

    def resolve(result):
        """
        Return absolute URL to file in portal

        result: Django model object, as in tsa_data.main
        return: String URL to MP3 file on media portal
        """
        data = PortalShortResolver._query_collection_id(result.unique_identifier)
        return PortalShortResolver._resolve_portal_url(data)

    def _query_collection_id(unique_identifier):
        """
        Gets portal metadata for a recording
        unique_identifier: String unique_identifier of a recording, as in TSA database
        returns JSON object
        """
        variables = {"filters": {
            "key_value": [{
                "key": "features.common.catalogNumber",
                "value": unique_identifier
            }]
        }}

        # read proxy settings from env variable (as may be set in .env)
        if 'HTTP_PROXY' in os.environ and 'HTTPS_PROXY' in os.environ:
            proxies = {
                'http': os.environ['HTTP_PROXY'],
                'https': os.environ['HTTPS_PROXY']
            }
        else:
            proxies = None

        response = requests.post(
                        PortalShortResolver.ENDPOINT_URL,
                        json={
                            'query': PortalShortResolver.QUERY,
                            'variables': variables},
                        proxies=proxies
                   )
        return response.json()

    def _resolve_portal_url(data):
        """
        Gets the web version of the audio file.
        data: JSON object, obtained from portal API
        returns URL to mp3 file on portal or None
        """
        search_results = data['data']['dsSearch']

        if search_results['count'] == 0:
            return None
        versions = data['data']['dsSearch']['documents'][0]['versions']
        for version in versions:
            if version['name'] == 'web' and 'audio/mpeg' in version['metadata']['mimetype']:
                return version['absolute_url']
        return None

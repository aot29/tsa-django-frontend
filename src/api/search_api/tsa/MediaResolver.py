# -*- coding: utf-8 -*-
import logging
import os
from os.path import exists
from abc import ABC, abstractmethod
import requests


class AbstractMediaResolver(ABC):
    """
    Find media based on catalogue number.
    """
    @abstractmethod
    def resolve(result):
        """Abstract class method"""
        raise NotImplementedError


class FileResolver(AbstractMediaResolver):
    """
    Get the file path to the full-size media files on the server, 
    for download through a view.
    Check view permissions in the view first.
    see search_api/tsa/download/views_audio.py
    """
    def resolve(result):
        pass

class PortalShortResolver(AbstractMediaResolver):
    """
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
        variables = { "filters": { 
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
        else: proxies = None

        response = requests.post(
                        PortalShortResolver.ENDPOINT_URL, 
                        json = {
                            'query': PortalShortResolver.QUERY, 
                            'variables': variables},
                        proxies = proxies
                   )
        return response.json()

    def _resolve_portal_url(data):
        """ 
        Gets the web version of the audio file.
        data: JSON object, obtained from portal API
        returns URL to mp3 file on portal or None
        """
        search_results = data['data']['dsSearch']
        if search_results['count'] == 0: return None
        versions = data['data']['dsSearch']['documents'][0]['versions']
        for version in versions:
            if version['name'] == 'web' and 'audio/mpeg' in version['metadata']['mimetype']:
                 return version['absolute_url']
        return None


class LocalShortResolver(AbstractMediaResolver):    

    def resolve(result):
        """
        Return absolute URL to local file
        
        result: Django model object, as in tsa_data.main
        return: String URL to local MP3 file
        """
        if not result.filename: return None

        # check if local file exists
        # MP3 folder SHORTS is set in .env 
        # and is mounted in docker-compose.yml
        short_file = '/var/apache/tierstimmenarchiv.de/html/recordings/%s_short.mp3' % result.filename
        if not exists(short_file): return None

        # return the (absolute) url of the file
        short_url_tpl = 'https://www.tierstimmenarchiv.de/recordings/%s_short.mp3'
        short_url = short_url_tpl % result.filename
        return short_url
        
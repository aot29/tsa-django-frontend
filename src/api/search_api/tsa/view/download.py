# -*- coding: utf-8 -*-

import logging
from django.shortcuts import render
from django.utils.encoding import smart_str
from django.http import HttpResponse
from search_api.tsa.handler.QueryHandler import DetailsQueryHandler
from search_api.tsa.view.TSAView import TSAView
from search_api.tsa.view.decorators import require_authentication, require_permission
from os.path import exists, getsize

class DownloadWav(TSAView):

    @require_authentication
    @require_permission('view_details')
    def get(self, request):
        context = self._prepare_context(request)

        try:
            # put GET parameters in a dict
            params = dict(request.GET.items())
    
            # if no recording id passed in get params, return empty form
            if 'unique_identifier' not in params:
                raise Exception('No recording id passed to request')

            handler = DetailsQueryHandler(request)
            results = handler.run()
            
            # if no recording matches this id, return empty form
            if len(results) != 1: 
                raise Exception('No recording matches id %s' % params['unique_identifier'])

            full_path, download_filename, download_length = self._resolve_filename(results)
            if not full_path:
                raise Exception('File not found id %s' % results[0].unique_identifier)

            # Create the HttpResponse object with the appropriate header.
            with open(full_path, 'rb') as fsock:
                response = HttpResponse(fsock.read())
                response['Content-Type'] = 'audio/wav'
                response['Content-Disposition'] = \
                    'attachment; filename=%s' % smart_str(download_filename)
                response['Content-Length'] = download_length
            return response

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)

    def _resolve_filename(self, results):
        """
        Put the filename together (change this)
        Check if the file exists.
        return full_path, download_filename, download_length
        """
        recording = results[0]

        # map collection names in main table to paths in /wavdata
        collections = {
            'FAB': 'recordings_Faber', 'FRA': 'recordings_Franke', 
            'J_Orn': 'recordings_J_Orn', 
            'SUB': 'recordings_Schubert', 'SSC': 'soundscapes', 
            'TAP': 'tapes', 'TSA': 'recordings',
            'vibro': 'recordings_vibro', 'VN': 'recordings_Vietnam'
        }

        # put together the path to the file        
        collection = recording.collection
        if recording.collection not in collections.keys():
            raise Exception('Unknown Collection %s' % collection)
        collection = collections[collection]
        filepath = recording.filepath
        download_filename = '%s.wav' % recording.filename
        # this is the path as mounted the container
        full_path = '/wavdata/%s/%s/%s' % (
                        collection, filepath, download_filename
                    )
        # check that the file exists on the server
        if not exists(full_path): 
            return None, None, None
        else:
            download_length = getsize(full_path)
            return full_path, download_filename, download_length

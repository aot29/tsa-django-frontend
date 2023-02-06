# -*- coding: utf-8 -*-
import logging
from django.shortcuts import render
from tsa.query.Query import BasketQuery
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication, require_permission
import csv
from django.http import HttpResponse, JsonResponse, FileResponse
import hashlib
import os
from zipfile import ZipFile


class BasketView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        List the recordings in the basket.
        The contents of the basket is stored in LocalStorage in the browser.
        The basket contains a list of unique_identifiers of recordings.

        Note that: basket contents is kept in the browser, because if the contents
        where stored in the databse, it would not be possible to tell apart
        the baskets of multiple guest users.

        Example:
            http://localhost:8000/search/basket.html?basket=FRA:Accipiter_gentilis_PF00001

        """
        context = self._prepare_context(request)
        try:
            # put GET parameters in a dict
            params = dict(request.GET.items())

            # No searchable get parameters, return empty form
            if self._params_empty(params):
                context['warning'] = 'empty_set'
                return render(request, 'search/search.html', context)

            # pass the parameters to a query handler object, run the query
            query = BasketQuery(request)
            results = query.run()

            if results:
                # requested audio files, return a zip file
                if 'audio_format' in params:
                    return self._zip_response(results, params)

                # only requested metadata, return the corresponding content type
                elif 'metadata_format' in params:
                    if params['metadata_format'] == "csv":
                        return self._csv_response(results)

                    if params['metadata_format'] == "json":
                        return self._json_response(results)

                else:
                    context['results'] = results
                    # requested columns, used in the "results/list.html" template
                    if 'requested' in params and params['requested']:
                        context['requested'] = params['requested'].split(',')
                    else:
                        # default fields defined in TSAView.py
                        context['requested'] = self.default_fields
                    # return results HTML
                    return render(request, 'results/basket.html', context)

            # no results: return search form and warning
            else:
                context['warning'] = 'empty_set'
                return render(request, 'search/search.html', context)

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)

    def _zip_response(self, results, params):
        """
        Zip the requested metadata and audio data to a zip file
        return: FileResponse
        """
        # create new folder if it doesn't already exist.
        # The name of the folder is hashed from the request parameters
        md5_str = hashlib.md5()
        md5_str.update(str(params).encode())
        folder_name = md5_str.hexdigest()
        folder_path = os.path.join('/tmp', folder_name)
        if not os.path.isdir(folder_path):
            os.makedirs(folder_path)

        # metadata was requested
        if 'metadata_format' in params:
            if params['metadata_format'] == "csv":
                with open(os.path.join(folder_path, 'animal_sound_archive.csv'), 'w') as csv_file:
                    self._write_csv(results, csv_file)

        # zip the dir
        file_path = '{}.zip'.format(folder_path)
        with ZipFile(file_path, 'w') as zip_file:
            for path, directories, files in os.walk(folder_path):
                for file in files:
                    file_name = os.path.join(path, file)
                    zip_file.write(file_name, file)

        # Return a FileResponse object with the appropriate ZIP header.
        return FileResponse(
            open(file_path, 'rb'),
            as_attachment=True,
            content_type='application/zip',
            filename='animal_sound_archive.zip'
        )

    def _csv_response(self, results):
        # Create the HttpResponse object with the appropriate CSV header.
        response = HttpResponse(
            content_type='text/csv',
            headers={'Content-Disposition': 'attachment; filename="animal_sound_archive.csv"'},
        )
        self._write_csv(results, response)
        return response

    def _write_csv(self, results, file_obj):
        """
        https://docs.python.org/3/library/csv.html

        results: Django query results
        file_obj: file-like object, may be response or a file
        """
        # required by Excel!!!
        writer = csv.writer(file_obj, delimiter=';')

        # write all rows returned from query into csv table
        writer.writerow(results.values()[0].keys())
        for row in results.values():
            writer.writerow(row.values())

    def _json_response(self, results):
        results_list = list(results.values())
        response = JsonResponse(results_list, safe=False)
        response['Content-Disposition'] = 'attachment; filename="animal_sound_archive.json"'
        return response

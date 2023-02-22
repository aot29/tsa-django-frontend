# -*- coding: utf-8 -*-
import logging
from django.shortcuts import render
from tsa.query.Query import BasketQuery, PagedBasketQuery
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication, require_permission
from tsa.media.MediaResolver import FileResolver
import csv
from django.http import HttpResponse, JsonResponse, FileResponse
import hashlib
import os
from zipfile import ZipFile
import shutil
import json
from tsa.media.Encoder import Mp3Encoder, FlacEncoder, WavLowEncoder
import unidecode
from api.user_models import Users, UserBasket


class BasketJson(TSAView):
    """
    Save and read the basket (logged-in users only)
    """
    @require_authentication
    def get(self, request):
        """
        Read the contents of the basket
        Returns 'error' when:
            * when not authenticated
            * when multiple baskets found
        """
        context, params = self._prepare_context(request)
        try:
            tsa_user = self._get_tsa_user(request)
            if self._user_basket_exists(tsa_user):
                user_basket = self._get_user_basket(tsa_user)
                return JsonResponse({'basket': json.loads(user_basket.contents)})

            else:
                return JsonResponse({'basket': None})

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': 'server_error'})

    @require_authentication
    def post(self, request):
        """
        Save the contents of the basket
        Returns true when save basket succeeded.
        Returns 'error' when:
            * when not authenticated
            * when multiple baskets found
        """
        context, params = self._prepare_context(request)
        logging.info(params)
        try:
            tsa_user = self._get_tsa_user(request)
            logging.info(params)
            if 'clear' in params and params['clear'] == 'true':
                self._clear_basket(tsa_user)
            elif 'contents' in params:
                self._save_basket(tsa_user, params)

            return JsonResponse({'Response': True})

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Response': False, 'Error': 'server_error'})

    def _clear_basket(self, tsa_user):
        """Delete basket
        """
        if self._user_basket_exists(tsa_user):
            user_basket = UserBasket.objects.using('user').get(user_id=tsa_user.user_id)
            user_basket.delete()

    def _save_basket(self, tsa_user, params):
        """
        Save contents in basket, create basket if it doen't exist
        """
        # create a basket for this user, if it didn't exist already
        if not self._user_basket_exists(tsa_user):
            UserBasket(
                user_id=tsa_user.user_id,
                contents=params['contents']
            ).save()

        # update existing basket
        else:
            user_basket = UserBasket.objects.using('user').get(user_id=tsa_user.user_id)
            user_basket.contents = params['contents']
            user_basket.save()

    def _get_tsa_user(self, request):
        """get the TSA user_id from the username
        (which is not the same as the Django user_id)
        param request: Django request object
        return: Django object
        """
        return Users.objects.using('user').get(user_name=request.user.username)

    def _user_basket_exists(self, tsa_user):
        """
        Checks whether the user already has a basket.
        param tsa_user: Django object, obtained from self._get_tsa_user(request)
        """
        return UserBasket.objects.using('user').filter(user_id=tsa_user.user_id).exists()

    def _get_user_basket(self, tsa_user):
        """
        Returns the contents of the user basket.
        Check first if the basket esists.
        param tsa_user: Django object, obtained from self._get_tsa_user(request)
        return: Django object
        raises: exception if basket does not exist
        """
        return UserBasket.objects.using('user').get(user_id=tsa_user.user_id)


class BasketView(TSAView):
    """Handle basket functions on the webinterface:
        display the basket page, download data"""
    CACHE = "/cache"

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        return self.post(request)

#    @require_authentication
#    @require_permission('search')
    def post(self, request):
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
        context, params = self._prepare_context(request)
        try:
            # put GET parameters in a dict
            # params = dict(request.GET.items())

            # No searchable get parameters, return empty form
            if self._params_empty(params):
                context['warning'] = 'empty_set'
                return render(request, 'search/search.html', context)

            # download requested
            if 'audio_format' in params or 'metadata_format' in params:
                return self._handle_download_request(request, params, context)

            # no download requested, display contents of basket
            else:
                return self._handle_display_request(request, params, context)

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)

    def _handle_download_request(self, request, params, context):
        """
        Uses a NON-PAGED query to get the metadata and/or audio data
        Returns either a CSV, a JSON, or a zipped file if audio was requested
        """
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

                elif params['metadata_format'] == "csv2":
                    return self._csv2_response(results, params)

                elif params['metadata_format'] == "csv3":
                    return self._csv3_response(results, params)

                elif params['metadata_format'] == "json":
                    return self._json_response(results)

        # no results: return search form and warning
        else:
            # context['warning'] = 'empty_basket'
            return render(request, 'search/search.html', context)

    def _handle_display_request(self, request, params, context):
        """
        Uses a PAGED query to get the metadata and/or audio data
        Renders the basket page
        """
        # pass the parameters to a query handler object, run the query
        query = PagedBasketQuery(request)
        results = query.run()

        if results:
            context['results'] = results

            # all the fields in the main table, used in the "settings" dialog
            context['field_list'] = query._get_field_list()

            # requested columns, used in the "results/list.html" template
            if 'requested' in params and params['requested']:
                context['requested'] = params['requested'].split(',')
            else:
                # default fields defined in TSAView.py
                context['requested'] = self.default_fields

            # return basket HTML
            return render(request, 'results/basket.html', context)

        # no results: return search form and warning
        else:
            # context['warning'] = 'empty_basket'
            return render(request, 'search/search.html', context)

    def _zip_response(self, results, params):
        """
        Zip the requested metadata and audio data to a zip file
        return: FileResponse
        """
        folder_path = self._make_zip_folder(params)

        # metadata was requested
        self._prepare_metadata(params, folder_path, results)

        # audio was requested
        self._prepare_audio_data(params, folder_path, results)

        # zip the dir
        file_path = self._zip(folder_path)

        # Return a FileResponse object with the appropriate ZIP header.
        return FileResponse(
            open(file_path, 'rb'),
            as_attachment=True,
            content_type='application/zip',
            filename='animal_sound_archive.zip'
        )

    def _prepare_metadata(self, params, folder_path, results):
        """put requested metadata in zip folder"""
        if 'metadata_format' in params:
            if params['metadata_format'] == "csv":
                with open(os.path.join(folder_path, 'animal_sound_archive.csv'), 'w')\
                        as csv_file:
                    self._write_csv(results.values(), csv_file)

            elif params['metadata_format'] == "json":
                with open(os.path.join(folder_path, 'animal_sound_archive.json'), 'w')\
                        as json_file:
                    json.dump(list(results.values()), json_file, default=str)

    def _prepare_audio_data(self, params, folder_path, results):
        """put requested audio data in zip folder"""
        if 'audio_format' in params:
            for result in results:
                try:
                    # path to original wav file
                    wav_path, wav_filename, _ = FileResolver.resolve([result])
                    if not wav_path:
                        raise ValueError('No WAV file in record')

                    if params['audio_format'] == "wav_high":
                        # do not convert
                        from_path = wav_path
                        filename = wav_filename

                    elif params['audio_format'] == "mp3":
                        from_path, filename, _ = Mp3Encoder.encode(wav_path)

                    elif params['audio_format'] == "flac":
                        from_path, filename, _ = FlacEncoder.encode(wav_path)

                    elif params['audio_format'] == "wav_low":
                        from_path, filename, _ = WavLowEncoder.encode(wav_path)

                    else:
                        raise Exception('Unknown audio format requested')

                    # copy to temp folder (before zipping in next method)
                    to_path = os.path.join(folder_path, filename)
                    shutil.copy(from_path, to_path)

                except ValueError as e:
                    # audio file not found etc, skip
                    logging.info("%s %s" % (result.unique_identifier, e))

    def _make_zip_folder(self, params):
        """create new folder if it doesn't already exist.
        The name of the folder is hashed from the request parameters"""

        md5_str = hashlib.md5()
        md5_str.update(str(params).encode())
        folder_name = md5_str.hexdigest()
        folder_path = os.path.join(BasketView.CACHE, folder_name)
        if not os.path.isdir(folder_path):
            os.makedirs(folder_path)
        return folder_path

    def _zip(self, folder_path):
        """ zip the dir """
        file_path = '{}.zip'.format(folder_path)
        with ZipFile(file_path, 'w') as zip_file:
            for path, directories, files in os.walk(folder_path):
                for file in files:
                    file_name = os.path.join(path, file)
                    zip_file.write(file_name, file)
        return file_path

    def _csv_response(self, results):
        # Create the HttpResponse object with the appropriate CSV header.
        response = HttpResponse(
            content_type='text/csv; charset=ISO-8859-1',  # required by Excel!!! (EU version)
            headers={'Content-Disposition': 'attachment; filename="animal_sound_archive.csv"'},
        )
        self._write_csv(results.values(), response)
        return response

    def _csv2_response(self, results, params):
        # Create the HttpResponse object with the appropriate CSV header.
        # Return only requested columns
        response = HttpResponse(
            content_type='text/csv; charset=ISO-8859-1',  # required by Excel!!! (EU version)
            headers={'Content-Disposition': 'attachment; filename="animal_sound_archive.csv"'},
        )
        if 'requested' in params and params['requested']:
            requested = params['requested'].split(',')
        else:
            requested = self.default_fields  # set in TSAView

        if 'order' in params and params['order']:
            orders = params['order'].split('|')
        else:
            orders = ['species']

        if 'sort' in params and params['sort']:
            sorts = params['sort'].split('|')
        else:
            sorts = ['asc']

        order_by = []
        for i, order in enumerate(orders):
            signed_order = order
            if sorts[i] == 'desc':
                signed_order = "-" + signed_order
            order_by.append(signed_order)

        results = results.order_by(*order_by).values(*requested)
        self._write_csv(results, response)
        return response

    def _csv3_response(self, results, params):
        # Create the HttpResponse object with the appropriate CSV header.
        # Return columns related to tape
        response = HttpResponse(
            content_type='text/csv; charset=ISO-8859-1',  # required by Excel!!! (EU version)
            headers={'Content-Disposition': 'attachment; filename="animal_sound_archive.csv"'},
        )
        requested = [
            'tape_identifier', 'tape_number', 'recording_number', 'track',
            'recording_date', 'species', 'filename',
            'start_position', 'end_position', 'duration',
            'locality', 'latitude', 'longitude',
            'visual_identification', 'sound_type', 'background_species',
            'sound_quality', 'notes', 'unique_identifier', 'description'
        ]
        order_by = ['tape_identifier', 'tape_number']

        results = results.order_by(*order_by).values(*requested)
        self._write_csv(results, response)
        return response

    def _encode_list(self, vals):
        """
        Handle characters that cannot be encoded into iso directly.
        BTW the CSV is rendered as iso because otherwise Excel...
        """
        resp = []
        for val in vals:
            try:
                str(val).encode('ISO-8859-1')
                resp.append(val)
            except UnicodeEncodeError:
                resp.append(unidecode.unidecode(val))
        return resp

    def _write_csv(self, result_values, file_obj):
        """
        https://docs.python.org/3/library/csv.html

        results: Django query results.values()
        file_obj: file-like object, may be response or a file
        """
        # required by Excel!!!
        writer = csv.writer(file_obj, delimiter=';')

        # write all rows returned from query into csv table
        writer.writerow(result_values[0].keys())
        for row in result_values:
            vals = self._encode_list(row.values())
            writer.writerow(vals)

    def _json_response(self, results):
        results_list = list(results.values())
        response = JsonResponse(results_list, safe=False)
        response['Content-Disposition'] = 'attachment; filename="animal_sound_archive.json"'
        return response

# -*- coding: utf-8 -*-

import logging
from django.shortcuts import render
from django.utils.encoding import smart_str
from django.http import HttpResponse
from tsa.query.Query import DetailsQuery
from tsa.media.MediaResolver import FileResolver, TapeLabelResolver, LocalShortResolver, LocalWavShortResolver
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication, require_permission
from tsa.media.Encoder import Mp3Encoder, FlacEncoder, WavLowEncoder
from abc import ABC, abstractmethod


class AbstractDownloadView(TSAView, ABC):

    @abstractmethod
    def get(self, request):
        """Abstract class method"""
        raise NotImplementedError

    def _read_file(self, request, short=False, format=None):
        # put GET parameters in a dict
        params = dict(request.GET.items())

        # if no recording id passed in get params, return empty form
        if 'unique_identifier' not in params:
            raise Exception('No recording id passed to request')

        query = DetailsQuery(request)
        results = query.run()

        # if no recording matches this id, return empty form
        if len(results) != 1:
            raise Exception('No recording matches id %s' % params['unique_identifier'])

        if short and format == 'wav':
            full_path, download_filename, download_length = LocalWavShortResolver.resolve(results[0])
        elif short and format == 'mp3':
            full_path, download_filename, download_length = LocalShortResolver.resolve(results[0])
        else:
            full_path, download_filename, download_length = FileResolver.resolve(results)
        if not full_path:
            raise Exception('File not found id %s' % results[0].unique_identifier)

        return full_path, download_filename, download_length


class DownloadPdf(AbstractDownloadView):
    """Download tape label as Pdf"""

#    @require_authentication
#    @require_permission('view_details')
    def get(self, request):
        context, params = self._prepare_context(request)

        try:
            # if no recording id passed in get params, return empty form
            if 'unique_identifier' not in params:
                raise Exception('No recording id passed to request')

            query = DetailsQuery(request)
            results = query.run()

            # if no recording matches this id, return empty form
            if len(results) != 1:
                raise Exception('No recording matches id %s' % params['unique_identifier'])

            full_path, download_filename, download_length = TapeLabelResolver.resolve(results[0])
            if not full_path:
                raise Exception('File not found id %s' % results[0].unique_identifier)

            # Create the HttpResponse object with the appropriate header.
            with open(full_path, 'rb') as fsock:
                response = HttpResponse(fsock.read())
                response['Content-Type'] = 'application/pdf'
                response['Content-Disposition'] = \
                    'attachment; filename=%s' % smart_str(download_filename)
                response['Content-Length'] = download_length
            return response

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)


class DownloadWav(AbstractDownloadView):

#    @require_authentication
#    @require_permission('view_details')
    def get(self, request):
        context, params = self._prepare_context(request)

        try:
            full_path, download_filename, download_length = self._read_file(request)
            # always return lowercase extention
            attachment_name = smart_str("%s.wav" % download_filename[:-4])
            # Create the HttpResponse object with the appropriate header.
            with open(full_path, 'rb') as fsock:
                response = HttpResponse(fsock.read())
                response['Content-Type'] = 'audio/wav'
                response['Content-Disposition'] = \
                    'attachment; filename=%s' % attachment_name
                response['Content-Length'] = download_length
            return response

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)


class DownloadShortWav(AbstractDownloadView):

    def get(self, request):
        context, params = self._prepare_context(request)

        try:
            full_path, download_filename, download_length = self._read_file(request, True, 'wav')
            # always return lowercase extention
            attachment_name = smart_str("%s.wav" % download_filename[:-4])
            # Create the HttpResponse object with the appropriate header.
            with open(full_path, 'rb') as fsock:
                response = HttpResponse(fsock.read())
                response['Content-Type'] = 'audio/wav'
                response['Content-Disposition'] = \
                    'attachment; filename=%s' % attachment_name
                response['Content-Length'] = download_length
            return response

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)


class DownloadShortMp3(AbstractDownloadView):

    def get(self, request):
        context, params = self._prepare_context(request)

        try:
            full_path, download_filename, download_length = self._read_file(request, True, 'mp3')

            # Create the HttpResponse object with the appropriate header.
            with open(full_path, 'rb') as fsock:
                response = HttpResponse(fsock.read())
                response['Content-Type'] = 'audio/mpeg'
                response['Content-Disposition'] = \
                    'attachment; filename=%s' % download_filename
                response['Content-Length'] = download_length
            return response

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)


class DownloadLowWav(AbstractDownloadView):

#    @require_authentication
#    @require_permission('view_details')
    def get(self, request):
        context, params = self._prepare_context(request)

        try:
            full_path, download_filename, download_length = self._read_file(request)

            # convert wav to low resolution wav
            full_low_path, low_filename, low_download_length = WavLowEncoder.encode(full_path)

            # Create the HttpResponse object with the appropriate header.
            with open(full_low_path, 'rb') as fsock:
                response = HttpResponse(fsock.read())
                response['Content-Type'] = 'audio/wav'
                response['Content-Disposition'] = \
                    'attachment; filename=%s' % smart_str(low_filename)
                response['Content-Length'] = low_download_length
            return response

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)


class DownloadMp3(AbstractDownloadView):

#    @require_authentication
#    @require_permission('view_details')
    def get(self, request):
        context, params = self._prepare_context(request)

        try:
            full_path, download_filename, download_length = self._read_file(request)

            # convert wav to mp3
            full_mp3_path, mp3_filename, mp3_download_length = Mp3Encoder.encode(full_path)

            # Create the HttpResponse object with the appropriate header.
            with open(full_mp3_path, 'rb') as fsock:
                response = HttpResponse(fsock.read())
                response['Content-Type'] = 'audio/mpeg'
                response['Content-Disposition'] = \
                    'attachment; filename=%s' % smart_str(mp3_filename)
                response['Content-Length'] = mp3_download_length
            return response

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)


class DownloadFlac(AbstractDownloadView):

#    @require_authentication
#    @require_permission('view_details')
    def get(self, request):
        context, params = self._prepare_context(request)

        try:
            full_path, download_filename, download_length = self._read_file(request)

            # convert wav to flac
            full_flac_path, flac_filename, flac_download_length = FlacEncoder.encode(full_path)

            # Create the HttpResponse object with the appropriate header.
            with open(full_flac_path, 'rb') as fsock:
                response = HttpResponse(fsock.read())
                response['Content-Type'] = 'audio/flac'
                response['Content-Disposition'] = \
                    'attachment; filename=%s' % smart_str(flac_filename)
                response['Content-Length'] = flac_download_length
            return response

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)

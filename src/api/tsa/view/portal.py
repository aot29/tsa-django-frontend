# -*- coding: utf-8 -*-
"""
Views to communicate with MfN medienportal.
"""
from tsa.view.TSAView import TSAView
from tsa.query.Query import PagedQuery
from django.http import JsonResponse
from django.forms.models import model_to_dict
from tsa.media.MediaResolver import LocalShortResolver, LocalWavShortResolver

import logging
logging.basicConfig(level='INFO')


class AllJsonView(TSAView):
    """
    List all unique_identifiers accessible to this user.
    Return paged results.

    Example:
        http://localhost:8000/search/all.json

    param order_by: name of a field in the Main table (default: 'species')
    param sort: asc|desc (default 'asc')
    param page: page to display, starting at 1 (default 1)
    param results_per_page: how many results per page (default 10)

    returns: JSON {page: <int>, total_pages: <int>, results[*unique_identifier: <string>]}
    """

    def get(self, request):
        context, params = self._prepare_context(request)
        try:
            # pass the parameters to a query handler object, run the query
            query = PagedQuery(request)
            page_obj = query.run()
            results_list = []
            for i, result in enumerate(page_obj.object_list):
                temp_result = model_to_dict(result)

                # attempt to get link to MP3 short
                _, _, download_length_mp3 = LocalShortResolver.resolve(result)
                if download_length_mp3 > 0:
                    temp_result['short_mp3'] = "https://tierstimmenarchiv.de/download_short.mp3?unique_identifier=%s" % result.unique_identifier

                # attempt to get link to WAV short
                _, _, download_length_wav = LocalWavShortResolver.resolve(result)
                if download_length_wav > 0:
                    temp_result['short_wav'] = "https://tierstimmenarchiv.de/download_short.wav?unique_identifier=%s" % result.unique_identifier

                results_list.append(temp_result)

            response = {
                'page': page_obj.number,
                'total_pages': page_obj.paginator.num_pages,
                'results': results_list
            }
            # serialize the results as JSON
            if len(results_list) > 0:
                return JsonResponse(response, safe=False)
            else:
                return JsonResponse({'Warning': 'empty set'})

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'error': str(error)})

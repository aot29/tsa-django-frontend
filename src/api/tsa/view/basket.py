# -*- coding: utf-8 -*-
import logging
from django.shortcuts import render
from tsa.query.Query import BasketQuery
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication, require_permission
import csv
from django.http import HttpResponse
from django.http import JsonResponse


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
                if 'metadata_format' in params:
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

    def _csv_response(self, results):
        # Create the HttpResponse object with the appropriate CSV header.
        response = HttpResponse(
            content_type='text/csv',
            headers={'Content-Disposition': 'attachment; filename="animal_sound_archive.csv"'},
        )

        # required by Excel!!!
        writer = csv.writer(response, delimiter=';')

        # write all rows returned from query into csv table
        writer.writerow(results.values()[0].keys())
        for row in results.values():
            writer.writerow(row.values())
        return response

    def _json_response(self, results):
        results_list = list(results.values())
        response = JsonResponse(results_list, safe=False)
        response['Content-Disposition'] = 'attachment; filename="animal_sound_archive.json"'
        return response

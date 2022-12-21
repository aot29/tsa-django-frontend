# -*- coding: utf-8 -*-
from django.http import JsonResponse
from tsa.query.Query import Query
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication, require_permission

import logging
logging.basicConfig(level='INFO')


class QueryJsonView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Query the recordings database.
        Get a list of entries corresponding to the GET parameters.
        The GET parameters are called the same as the fields in the model.
        Unknown parameters (e.g. with a typo) are ignored.

        Example:
            http://localhost:8000/search/query.json?species=Accipiter%20gentilis&locality=Oberholz

        Returns response in JSON format:
        * If results found: JSON of recordings metadata with all the fields in the Main model.
        * If no parameters are given: returns {"Warning": "empty set"}
        * If no results: {"Warning": "empty set"}
        """
        try:
            # put GET parameters in a dict
            params = dict(request.GET.items())

            if self._params_empty(params):
                # return warning if no params given
                return JsonResponse({'Warning': 'no search parameters found'})

            # pass the parameters to a query handler object, run the query
            query = Query(request)
            results = query.run()

            # serialize the results as JSON
            # serialize by hand as some attributes (short_url)
            # are not in the mode.
            # calling result.values() would return a dict with only keys from the model
            if len(results) > 0:
                results_list = list(results.values())
                for i,result in enumerate(results_list):
                    result['short_url'] = results[i].short_url
                return JsonResponse(results_list, safe=False)
            else:
                return JsonResponse({'Warning': 'empty set'})

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class DetailsJsonView(TSAView):

    @require_authentication
    @require_permission('view_details')
    def get(self, request):
        """
        Show details of a single recording identified by unique_id, passed as GET parameter.
        Any other GET parameters are ignored.
        The GET parameter unique_id corresponds to the field unique_identifier in the model,
        which is the primary key of the table (note that the primary key used to be species).

        Example:
            http://localhost:8000/search/showdetails.json?unique_identifier=TSA:Accipiter_gentilis_CoMC_28_3_1

        Returns response in JSON format:
        * If found: JSON of recording metadata with all the fields in the Main model.
        * If no unique_id is given: returns {"error": "'unique_id'"}
        """
        try:
            # pass the parameters to a query handler object, run the query
            query = Query(request)
            results = query.run()

            # serialize the results as JSON
            if len(results) > 0:
                return JsonResponse(list(results.values()), safe=False)
            else:
                return JsonResponse({'warning': 'empty_set'})

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'error': str(error)})


class FieldListJsonView(TSAView):
    """
    List all the fields in the Main model

    Example:
        http://localhost:8000/search/field_list.json

    Returns JSON list of field names
    """
    @require_authentication
    @require_permission('search')
    def get(self, request):
        try:
            query = Query(request)
            field_list = query._get_field_list()
            return JsonResponse(field_list, safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})
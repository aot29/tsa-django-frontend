# -*- coding: utf-8 -*-
import logging
from django.http import JsonResponse
from search_api.tsa.handler.TaxonHandler import TaxonHandler
from search_api.tsa.view.TSAView import TSAView
from search_api.tsa.view.decorators import require_authentication, require_permission

logging.basicConfig(level='INFO')


class TaxonJsonView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Query taxa in the database. Taxa are stored in the System table.
        
        Example: 
            http://localhost:8000/search/taxon.json?class=Aves
    
        Returns response in JSON format:
        * If results found: JSON list of children id's.
        * If no parameters are given: returns list of classes
        * If no results: {"Warning": "empty set"}
        """
        try:
            # pass the request to a query handler object, run the query
            handler = TaxonHandler(request)
            results = handler.run()
    
            # serialize the results as JSON
            if len(results) > 0:
                return JsonResponse(results, safe=False)
            else:
                return JsonResponse({'Warning': 'empty set'})
    
        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})
    
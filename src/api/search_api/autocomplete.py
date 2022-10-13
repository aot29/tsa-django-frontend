# -*- coding: utf-8 -*-
import logging
from django.http import JsonResponse
from search_api.AutocompleteHandler import SpeciesAutocompleteHandler, EnglishNameAutocompleteHandler


def autocomplete(request):
    """
    Provide a list of autocomplete options 
    from the 'system' table.

    Example: 
        http://localhost:8000/search/autocomplete.json?q=acc&field=species
    
    Return a JSON list.
    """
    try:
        # which field is requested by the autocomplete
        field = request.GET['field']
        # put requested unique_id in the params dict
        # (the query key passed by bootstrap 
        # for autocomplete is always named 'q')
        if field == 'species':
            params = dict({'species': request.GET['q']})
            # pass the parameters to a query handler object, run the query        
            handler = SpeciesAutocompleteHandler(params)

        elif field == 'english_name': 
            params = dict({'english_name': request.GET['q']})
            # pass the parameters to a query handler object, run the query        
            handler = EnglishNameAutocompleteHandler(params)
        results = handler.run()

        # serialize the results as JSON
        if len(results) > 0:
            return JsonResponse(list(results), safe=False)
        else:
            return JsonResponse({'Warning': 'empty set'})
        
    except Exception as error:
        logging.error(error)
        return JsonResponse({'Error': str(error)})



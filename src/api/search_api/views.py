import logging
from django.shortcuts import render
from django.http import JsonResponse
from .QueryHandler import QueryHandler, PagedQueryHandler

logging.basicConfig(level='INFO')

def query_json(request):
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

        if _params_empty(params):
            # return empty form
            return JsonResponse({'Warning': 'no search parameters found'})

        # pass the parameters to a query handler object, run the query
        handler = QueryHandler(params)
        results = handler.run()
        
        # serialize the results as JSON
        if len(results) > 0:
            return JsonResponse(list(results.values()), safe=False)
        else:
            return JsonResponse({'Warning': 'empty set'})

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})

def query_html(request):
    """
    Query the recordings database using a HTML form. 
    Get a list of entries corresponding to the GET parameters.
    
    Most GET parameters are called the same as the fields in the model,
    bit there are exceptions, e.g. from_year, to_year, ...
    Unknown parameters (e.g. with a typo) are ignored.
    
    Example: 
        http://localhost:8000/search/query.html?species=Accipiter%20gentilis&locality=Oberholz

    Returns response in HTML format:
    * If results found: HTML display of abbreviated recordings metadata.
    * If no parameters are given: returns input form HTML
    * If no results: returns input form HTML and warning.
    """
    try:
        # put GET parameters in a dict
        params = dict(request.GET.items())

        if _params_empty(params):
            # return empty form
            return render(request, 'search/search.html', None)

        else:
            # pass the parameters to a query handler object, run the query
            handler = PagedQueryHandler(params)
            results = handler.run()
 
            # serialize the results as HTML
            if results:
                context = {'results': results}
                # return results HTML
                return render(request, 'results/list.html', context)
            else:
                # return HTML form and warning
                return render(request, 'search/search.html', {'warning': 'empty_set'})

    except Exception as error:
        logging.exception(error)
        return render(request, 'search/search.html', {'error': 'Server-side error'})

def showdetails_json(request):
    """
    Show details of a single recording identified by unique_id, passed as GET parameter. 
    Any other GET parameters are ignored.
    The GET parameter unique_id corresponds to the field unique_identifier in the model, 
    which is the primary key of the table (note that the primary key used to be species).

    Example: 
        http://localhost:8000/search/showdetails.json?unique_id=TSA:Accipiter_gentilis_CoMC_28_3_1

    Returns response in JSON format:
    * If found: JSON of recording metadata with all the fields in the Main model.
    * If no unique_id is given: returns {"error": "'unique_id'"}
    """
    try:
        # put requested unique_id in the params dict
        params = dict({'unique_identifier': request.GET['unique_id']})

        # pass the parameters to a query handler object, run the query
        handler = QueryHandler(params)
        results = handler.run()
        
        # serialize the results as JSON
        if len(results) > 0:
            return JsonResponse(results, safe=False)
        else:
            return JsonResponse({'warning': 'empty_set'})
        
    except Exception as error:
        logging.exception(error)
        return JsonResponse({'error': str(error)})

    
def _params_empty(params):
    """Checks if params list is empty or contains no values."""
    is_empty = True
    if not params or len(params) == 0:
        is_empty = True
    for key, val in params.items():
        if len(val) > 0:
            is_empty = False
            break
    return is_empty

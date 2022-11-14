# -*- coding: utf-8 -*-
import logging
from django.http import JsonResponse
from search_api.AutocompleteHandler import SpeciesAutocompleteHandler, EnglishNameAutocompleteHandler, GermanNameAutocompleteHandler
from search_api.AutocompleteHandler import CountriesHandler, StatesHandler, AreasHandler, SceneHandler, LocalitiesHandler
from search_api.AutocompleteHandler import RecordistHandler, EquipmentHandler, CollectionHandler, HabitatHandler, SoundTypeHandler, UidHandler

def species(request):
    """
    Provide a list of autocomplete options 
    from the 'system' table.

    Example: 
        http://localhost:8000/search/species.json?q=acc&field=species
    
    Return a JSON list.
    """
    try:
        # which field is requested by the autocomplete
        field = request.GET['field']

        # put requested unique_id in the params dict
        # (the query key passed by bootstrap 
        # for autocomplete is always named 'q')
        
        # species latin name was requested
        if field == 'species':
            params = dict({
                    'species': request.GET['q'],
                    'language': request.GET['language']
                })
            # pass the parameters to a query handler object, run the query        
            handler = SpeciesAutocompleteHandler(params)

        # species common name was requested
        elif field == 'common_name': 
            params = dict({'common_name': request.GET['q']})
            language = request.GET['language']

            # instantiate handler according to language
            if language == 'english':
                handler = EnglishNameAutocompleteHandler(params)
            elif language == 'deutsch':
                handler = GermanNameAutocompleteHandler(params)
            else:
                raise Exception('unknown language requested')

        # pass the parameters to a query handler object, run the query        
        results = handler.run()

        # serialize the results as JSON
        if len(results) > 0:
            return JsonResponse(list(results), safe=False)
        else:
            return JsonResponse({'Warning': 'empty set'})
        
    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})


def countries(request):
    """
    Search countries (or regions) 
    in the "Laender" table of the database.
    
    Example: 
        http://localhost:8000/search/countries.json?q=ger&language=english    
 
    Return a JSON list.
    """
    try:
        params = dict({
                'country': request.GET['q'], 
                'language': request.GET['language']
            })
        
        handler = CountriesHandler(params)
        results = handler.run()
        return JsonResponse(list(results), safe=False)

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})

def states(request):
    """
    Search states (or regions) 
    in the "Main" table of the database (not in the "Laender" table).
    State names are not translated.
    
    Example: 
        http://localhost:8000/search/states.json?q=canar    
 
    Return a JSON list.
    """
    try:
        params = dict({
                'state': request.GET['q']
            })
        
        handler = StatesHandler(params)
        results = handler.run()
        return JsonResponse(list(results), safe=False)

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})

def areas(request):
    """
    Search administrative areas 
    in the "Main" table of the database (not in the "Laender" table).
    Administrative area names are not translated.
    
    Example: 
        http://localhost:8000/search/areas.json?q=berlin   
 
    Return a JSON list.
    """
    try:
        params = dict({
                'area': request.GET['q']
            })
        
        handler = AreasHandler(params)
        results = handler.run()
        return JsonResponse(list(results), safe=False)

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})

def scenes(request):
    """
    Search scenic areas 
    in the "Main" table of the database (not in the "Laender" table).
    Scenic area names are not translated.
    
    Example: 
        http://localhost:8000/search/scenes.json?q=pyr   
 
    Return a JSON list.
    """
    try:
        params = dict({
                'scene': request.GET['q']
            })
        
        handler = SceneHandler(params)
        results = handler.run()
        return JsonResponse(list(results), safe=False)

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})

def localities(request):
    """
    Search localities 
    in the "Main" table of the database (not in the "Laender" table).
    Locality names are not translated.
    
    Example: 
        http://localhost:8000/search/localities.json?q=isla   
 
    Return a JSON list.
    """
    try:
        params = dict({
                'locality': request.GET['q']
            })
        
        handler = LocalitiesHandler(params)
        results = handler.run()
        return JsonResponse(list(results), safe=False)

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})

def recordist(request):
    """
    Search recordists (authors / persons) in the "Main" table of the database
    
    Example: 
        http://localhost:8000/search/recordist.json?q=att   
 
    Return a JSON list.
    """
    try:
        params = dict({
                'recordist': request.GET['q']
            })
        
        handler = RecordistHandler(params)
        results = handler.run()
        return JsonResponse(list(results), safe=False)

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})

def equipment(request):
    """
    Search recording equipment in the "Main" table of the database
    
    Example: 
        http://localhost:8000/search/equipment.json?q=nag   
 
    Return a JSON list.
    """
    try:
        params = dict({
                'equipment': request.GET['q']
            })
        
        handler = EquipmentHandler(params)
        results = handler.run()
        return JsonResponse(list(results), safe=False)

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})

def collection(request):
    """
    Search collection (acronyms) in the "Main" table of the database
    
    Example: 
        http://localhost:8000/search/collection.json?q=orn   
 
    Return a JSON list.
    """
    try:
        params = dict({
                'collection': request.GET['q']
            })
        
        handler = CollectionHandler(params)
        results = handler.run()
        return JsonResponse(list(results), safe=False)

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})

def uid(request):
    """
    Search unique_identifiers in the "Main" table of the database
    
    Example: 
        http://localhost:8000/search/UID.json?q=FRA
 
    Return a JSON list.
    """
    try:
        params = dict({
                'unique_identifier': request.GET['q']
            })
        
        handler = UidHandler(params)
        results = handler.run()
        return JsonResponse(list(results), safe=False)

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})


def habitats(request):
    """
    Search habitat in the "Main" table of the database
    
    Example: 
        http://localhost:8000/search/habitats.json?q=woo   
 
    Return a JSON list.
    """
    try:
        params = dict({
                'habitat': request.GET['q']
            })
        
        handler = HabitatHandler(params)
        results = handler.run()
        return JsonResponse(list(results), safe=False)

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})

def sound_types(request):
    """
    Search sound_type in the "Main" table of the database
    
    Example: 
        http://localhost:8000/search/sound_types.json?q=call   
 
    Return a JSON list.
    """
    try:
        params = dict({
                'sound_type': request.GET['q']
            })
        
        handler = SoundTypeHandler(params)
        results = handler.run()
        return JsonResponse(list(results), safe=False)

    except Exception as error:
        logging.exception(error)
        return JsonResponse({'Error': str(error)})

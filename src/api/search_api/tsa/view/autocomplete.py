# -*- coding: utf-8 -*-
import logging
from django.http import JsonResponse
from search_api.tsa.handler.AutocompleteHandler import \
    SpeciesAutocompleteHandler, EnglishNameAutocompleteHandler, \
    GermanNameAutocompleteHandler, CountriesHandler, StatesHandler, \
    AreasHandler, SceneHandler, LocalitiesHandler, RecordistHandler, \
    EquipmentHandler, CollectionHandler, HabitatHandler, SoundTypeHandler, \
    UidHandler
from search_api.tsa.view.TSAView import TSAView
from search_api.tsa.view.decorators import require_authentication, require_permission
from abc import ABC, abstractmethod


class SpeciesView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Provide a list of autocomplete options 
        from the 'system' table.
    
        Example: 
            http://localhost:8000/autocomplete/species.json?q=acc&field=species
        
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

class CountriesView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Search countries (or regions) 
        in the "Laender" table of the database.
        
        Example: 
            http://localhost:8000/autocomplete/countries.json?q=ger&language=english    
     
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

class StatesView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Search states (or regions) 
        in the "Main" table of the database (not in the "Laender" table).
        State names are not translated.
        
        Example: 
            http://localhost:8000/autocomplete/states.json?q=canar    
     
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

class AreasView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Search administrative areas 
        in the "Main" table of the database (not in the "Laender" table).
        Administrative area names are not translated.
        
        Example: 
            http://localhost:8000/autocomplete/areas.json?q=berlin   
     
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

class ScenesView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Search scenic areas 
        in the "Main" table of the database (not in the "Laender" table).
        Scenic area names are not translated.
        
        Example: 
            http://localhost:8000/autocomplete/scenes.json?q=pyr   
     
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

class LocalitiesView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Search localities 
        in the "Main" table of the database (not in the "Laender" table).
        Locality names are not translated.
        
        Example: 
            http://localhost:8000/autocomplete/localities.json?q=isla   
     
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

class RecordistView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Search recordists (authors / persons) in the "Main" table of the database
        
        Example: 
            http://localhost:8000/autocomplete/recordist.json?q=att   
     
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

class EquipmentView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Search recording equipment in the "Main" table of the database
        
        Example: 
            http://localhost:8000/autocomplete/equipment.json?q=nag   
     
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

class CollectionView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Search collection (acronyms) in the "Main" table of the database
        
        Example: 
            http://localhost:8000/autocomplete/collection.json?q=orn   
     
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

class UidView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Search unique_identifiers in the "Main" table of the database
        
        Example: 
            http://localhost:8000/autocomplete/UID.json?q=FRA
     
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


class HabitatsView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Search habitat in the "Main" table of the database
        
        Example: 
            http://localhost:8000/autocomplete/habitats.json?q=woo   
     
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

class SoundTypesView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Search sound_type in the "Main" table of the database
        
        Example: 
            http://localhost:8000/autocomplete/sound_types.json?q=call   
     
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

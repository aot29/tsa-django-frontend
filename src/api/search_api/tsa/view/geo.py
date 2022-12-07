# -*- coding: utf-8 -*-

# 
# see https://docs.djangoproject.com/en/4.1/howto/outputting-csv/
#

import logging
from simplekml import Kml
from geojson import Point, Feature, FeatureCollection
from django.http import HttpResponse
from django.http import JsonResponse
from search_api.tsa.handler.QueryHandler import QueryHandler
from search_api.tsa.view.TSAView import TSAView
from search_api.tsa.view.decorators import require_authentication, require_permission


class GeoKmlView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Get Keyhole Markup Language (KML) list of recording geodata.
        
        Example: 
            http://localhost:8000/search/geo.kml?species=Accipiter%20gentilis
    
        Returns response in KML format:
        * If results found: KML of recording locations.
        * If no parameters are given: returns a warning
        * If no results: a warning
        """
        try:
            # put GET parameters in a dict
            params = dict(request.GET.items())
    
            if self._params_empty(params):
                # return empty form
                return 'Warning: no search parameters found'
    
            # pass the parameters to a query handler object, run the query
            handler = QueryHandler(request)
            results = handler.run()
            
            # serialize the results as KML
            if len(results) > 0:
                kml = Kml(name='TSA')
                for result in results.values():
                    if 'longitude' in result.keys() and result['longitude'] \
                        and 'latitude' in result.keys() and result['latitude']:
                        kml.newpoint(
                            name=result['unique_identifier'],
                            coords=[(result['longitude'], result['latitude'])]
                        )
                # Create the HttpResponse object with the appropriate KML header.
                response = HttpResponse(
                    kml.kml(),
                    content_type='application/kml',
                    headers={'Content-Disposition': 'attachment; filename="tsa.kml"'},
                )
                return response
            else:
                return 'Warning: empty set'
    
        except Exception as error:
            logging.exception(error)
            return "Error: ${str(error)}"


class GeoJsonView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        Get GeoJSON list of recording geodata.
        
        Example: 
            http://localhost:8000/search/geo.json?species=Accipiter%20gentilis
    
        Returns response in GeoJSON format:
        * If results found: GeoJSON of recording locations.
        * If no parameters are given: returns a warning
        * If no results: a warning
        """
        try:
            # put GET parameters in a dict
            params = dict(request.GET.items())
    
            if self._params_empty(params):
                # return empty form
                return 'Warning: no search parameters found'
    
            # pass the parameters to a query handler object, run the query
            handler = QueryHandler(request)
            results = handler.run()
    
            # serialize the results as GeoJSON        
            if len(results) > 0:
                features = []
                for result in results.values():
                    if 'longitude' in result.keys() and result['longitude'] \
                        and 'latitude' in result.keys() and result['latitude']:
                        point = Point((result['longitude'], result['latitude']))
                        feature = Feature(
                                    geometry=point,
                                    properties={
                                        'unique_identifier': result['unique_identifier']
                                    }
                                  )
                        features.append(feature)
                        
                geo_json = FeatureCollection(features)                
                return JsonResponse(geo_json, safe=False)
    
            else:
                return JsonResponse({'Warning': 'empty set'})
            
        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})
    

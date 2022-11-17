from django.shortcuts import render, redirect
from .handlers import PagedQueryHandler, DetailsQueryHandler, MapQueryHandler
import statistics
from django.conf import settings
from search_api.tsa.TSAView import TSAView

import logging
logging.basicConfig(level='INFO')


class QueryView(TSAView):
    def get(self, request):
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
            #logging.info(TSAGuestBackend().get_user(1).is_authenticated)
            #logging.info([s for s in Session.objects.all()])
            #logging.info(request.session['user_id'])
            logging.info(request.user.is_authenticated)
            if not request.user.is_authenticated:
                # no authenticated or anonymous guest user, redirect to login page
                return redirect(settings.LOGOUT_REDIRECT_URL)
            
            # put GET parameters in a dict
            params = dict(request.GET.items())
    
            if self._params_empty(params):
                # return empty form
                return render(request, 'search/search.html', None)
    
            else:
                # pass the parameters to a query handler object, run the query
                handler = PagedQueryHandler(request)
                results = handler.run()
     
                # serialize the results as HTML
                if results:
                    context = {'results': results}
                    # return results HTML
                    return render(request, 'results/list.html', context)
    
                # if the only parameter is language, return search form
                elif len(params)==1 and 'language' in params:
                    return render(request, 'search/search.html', None)
    
                # no results: return search form and warning
                else:
                    return render(request, 'search/search.html', {'warning': 'empty_set'})
    
        except Exception as error:
            logging.exception(error)
            return render(request, 'search/search.html', {'error': 'server_error'})


class MapView(TSAView):
    def get(self, request):
        """
        Show a map of recording locations.
        Maps are plotted using Leaflet (https://leafletjs.com/) and OpenStreetMap (https://osm.org).
    
        Maps don't use a pager, but return at most max_results (default 200).
        Only results with coordinates are considered.
        
        Example: 
            http://localhost:8000/search/map.html?species=Garrulus+glandarius&state=Brandenburg
    
        Returns response in HTML format:
        * If results found: Map display of recordings locations.
        * If no parameters are given: returns input form HTML
        * If no results: returns input form HTML and warning.
        """
        try:
            # maximum number of results returned in a map
            max_results = 200
            
            # put GET parameters in a dict
            params = dict(request.GET.items())
    
            if self._params_empty(params):
                # return empty form
                return render(request, 'search/search.html', None)
            else:
                # always filter for coords 
                #request.GET['has_coords'] = 'true'
                # pass the parameters to a query handler object, run the query
                # don't use a pager for the map
                handler = MapQueryHandler(request)
                results = handler.run()
    
                # serialize the results as HTML
                if results:
                    results_returned = results.values()[:min(max_results, len(results))]
                    # extract coordinates from results
                    latitudes = [result['latitude'] for result in results_returned if result['latitude'] is not None]
                    longitudes = [result['longitude'] for result in results_returned if result['latitude'] is not None]
                    if len(latitudes) > 0 and len(longitudes) > 0:
                        context = {
                            'results': results_returned,
                            'result_total': len(results),
                            'results_returned': len(results_returned),
                            'mean_latitude': statistics.mean(latitudes),
                            'mean_longitude': statistics.mean(longitudes),
                            'max_latitude': max(latitudes),
                            'max_longitude': max(longitudes),
                            'min_latitude': min(latitudes),
                            'min_longitude': min(longitudes),
                        }
                        # add a warning if results have been truncated to max_results
                        if len(results_returned) < len(results):
                            context['warning'] = 'warning_truncated'
                        # plot results on map
                        return render(request, 'results/map_list.html', context)
                    else:
                        # there are results, but none with geographical coordinates
                        return render(request, 'results/map_list.html', {'warning': 'no_coords'})
    
                # if the only parameter is language, return search form
                elif len(params)==1 and 'language' in params:
                    return render(request, 'search/search.html', None)
    
                # no results: return search form and warning
                else:
                    return render(request, 'search/search.html', {'warning': 'no_coords'})
    
        except Exception as error:
            logging.exception(error)
            return render(request, 'search/search.html', {'error': 'server_error'})


class DetailsView(TSAView):
    def get(self, request):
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
            # pass the parameters to a query handler object, run the query
            handler = DetailsQueryHandler(request)
            results = handler.run()
            
            # serialize the results as HTML
            if results:
                context = {
                    'result': results[0]
                }
                # return results HTML
                return render(request, 'results/details.html', context)
            # no results: return search form and warning
            else:
                return render(request, 'search/search.html', {'warning': 'empty_set'})
            
        except Exception as error:
            logging.exception(error)
            return render(request, 'search/search.html', {'error': 'server_error'})
    

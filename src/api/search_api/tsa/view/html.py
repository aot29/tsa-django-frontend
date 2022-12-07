from django.shortcuts import render
from search_api.tsa.handler.QueryHandler import PagedQueryHandler, DetailsQueryHandler, MapQueryHandler
import statistics
from search_api.tsa.view.TSAView import TSAView
from search_api.tsa.view.decorators import require_authentication, require_permission


import logging
logging.basicConfig(level='INFO')

class QueryView(TSAView):

    @require_authentication
    @require_permission('search')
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
        context = self._prepare_context(request)
        try:

            # put GET parameters in a dict
            params = dict(request.GET.items())
    
            if self._params_empty(params):
                # return empty form
                return render(request, 'search/search.html', context)

            else:
                # pass the parameters to a query handler object, run the query
                handler = PagedQueryHandler(request)
                results = handler.run()
     
                # serialize the results as HTML
                if results:
                    context['results'] = results
                    # return results HTML
                    return render(request, 'results/list.html', context)
    
                # no results: return search form and warning
                else:
                    context['warning'] = 'empty_set'
                    return render(request, 'search/search.html', context)

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)


class MapView(TSAView):

    @require_authentication
    @require_permission('search')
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
        context = self._prepare_context(request)
        try:
            # maximum number of results returned in a map
            max_results = 200
            
            # put GET parameters in a dict
            params = dict(request.GET.items())
    
            if self._params_empty(params):
                # return empty form
                return render(request, 'search/search.html', context)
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
                    # map parameters are passed to template in the context dict
                    if len(latitudes) > 0 and len(longitudes) > 0:
                        context['results'] = results_returned
                        context['result_total'] = len(results)
                        context['results_returned'] = len(results_returned)
                        context['mean_latitude'] = statistics.mean(latitudes)
                        context['mean_longitude'] = statistics.mean(longitudes)
                        context['max_latitude'] = max(latitudes)
                        context['max_longitude'] = max(longitudes)
                        context['min_latitude'] = min(latitudes)
                        context['min_longitude'] = min(longitudes)
                        # add a warning if results have been truncated to max_results
                        if len(results_returned) < len(results):
                            context['warning'] = 'warning_truncated'
                        # plot results on map
                        return render(request, 'results/map_list.html', context)
                    else:
                        # there are results, but none with geographical coordinates
                        context['warning'] = 'no_coords'
                        return render(request, 'results/map_list.html', context)
    
                # no results: return search form and warning
                else:
                    context['warning'] = 'no_coords'
                    return render(request, 'search/search.html', context)
    
        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)


class DetailsView(TSAView):

    @require_authentication
    @require_permission('view_details')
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
        context = self._prepare_context(request)
        try:
            # pass the parameters to a query handler object, run the query
            handler = DetailsQueryHandler(request)
            results = handler.run()
            
            # serialize the results as HTML
            if results:
                context['result'] = results[0]
                # return results HTML
                return render(request, 'results/details.html', context)
            # no results: return search form and warning
            else:
                context['warning'] = 'empty_set'
                return render(request, 'search/search.html', context)
            
        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)
    

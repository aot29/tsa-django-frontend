# -*- coding: utf-8 -*-
import logging
from django.shortcuts import render
from tsa.query.Query import MapQuery
import statistics
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication, require_permission

class MapView(TSAView):

#    @require_authentication
#    @require_permission('search')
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
        context, params = self._prepare_context(request)
        try:

            # put GET parameters in a dict
            params = dict(request.GET.items())

            # maximum number of results returned in a map
            if 'map_max' in params and params['map_max']:
                max_results = int(params['map_max'])
            else:
                max_results = 200

            if self._params_empty(params):
                # return empty form
                return render(request, 'search/search.html', context)
            else:
                # always filter for coords
                # request.GET['has_coords'] = 'true'
                # pass the parameters to a query handler object, run the query
                # don't use a pager for the map
                query = MapQuery(request)
                results = query.run()

                # serialize the results as HTML
                if results:
                    results_returned = results.values()[:min(max_results, len(results))]
                    # extract coordinates from results
                    latitudes = [result['latitude'] for result in results_returned
                                 if result['latitude'] is not None]
                    longitudes = [result['longitude'] for result in results_returned
                                  if result['latitude'] is not None]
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

                # no results: return empty map and warning
                else:
                    context['warning'] = 'no_coords'
                    context['mean_latitude'] = 0
                    context['mean_longitude'] = 0
                    context['max_latitude'] = 90
                    context['max_longitude'] = 90
                    context['min_latitude'] = -90
                    context['min_longitude'] = -90
                    return render(request, 'results/map_list.html', context)

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)

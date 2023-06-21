from django.shortcuts import render
from tsa.query.Query import PagedQuery, DetailsQuery
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication, require_permission
from tsa.media.MediaResolver import FileResolver

import logging
logging.basicConfig(level='INFO')


class QueryView(TSAView):

#    @require_authentication
#    @require_permission('search')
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
        context, params = self._prepare_context(request)
        try:
            # No searchable get parameters, return empty form
            if self._params_empty(params):
                return render(request, 'search/search.html', context)

            # requested editing the previous search,
            # so pass all parameters to the search form to fill it
            if 'edit_search' in params and params['edit_search'] == 'true':
                return render(request, 'search/search.html', context)

            else:
                # pass the parameters to a query handler object, run the query
                query = PagedQuery(request)
                results = query.run()
                for entry in results:
                    logging.error(entry)

                if results:
                    context['results'] = results

                    # all the fields in the main table, used in the "settings" dialog
                    context['field_list'] = query._get_field_list()

                    # requested columns, used in the "results/list.html" template
                    if 'requested' in params and params['requested']:
                        context['requested'] = params['requested'].split(',')
                    else:
                        # default fields defined in TSAView.py
                        context['requested'] = self.default_fields
                    logging.info(context)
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


class DetailsView(TSAView):

#    @require_authentication
#    @require_permission('view_details')
    def get(self, request, *args, **kwargs):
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
        context, params = self._prepare_context(request)
        try:
            # pass the parameters to a query handler object, run the query
            query = DetailsQuery(request)
            results = query.run()

            # serialize the results as HTML
            if results:
                # return results HTML
                context['result'] = results[0]
                # Many recordings have wrong filename entries (deleted, misspelled, etc.),
                # so check that they actually exist
                context['file_check'] = FileResolver.resolve(results)[0] is not None
                return render(request, 'results/details.html', context)

            # no results: return search form and warning
            else:
                context['warning'] = 'empty_set'
                return render(request, 'search/search.html', context)

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)

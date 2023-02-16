# -*- coding: utf-8 -*-

#
# see https://docs.djangoproject.com/en/4.1/howto/outputting-csv/
#

import logging
import csv
from django.http import HttpResponse
from tsa.query.Query import Query
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication, require_permission


class CsvView(TSAView):
    """
    View for CSV representation of query results.
    Used in the "Download CSV file" button.

    Example:
        http://localhost:8000/search/query.csv?species=Accipiter%20gentilis&locality=Oberholz
    """

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Query the recordings database.
        Get a list of entries corresponding to the GET parameters.
        Most GET parameters are called the same as the fields in the model.
        Except date ranges, species common names and 'has_coords' (see Query._register_all_filters)
        Unknown parameters (e.g. with a typo) are ignored.

        Returns response in CSV format:
        * If results found: CSV of recordings metadata with all the fields in the Main model.
        * If no parameters are given: returns a warning
        * If no results: a warning
        """
        try:
            # put GET parameters in a dict
            params = dict(request.GET.items())

            # Create the HttpResponse object with the appropriate CSV header.
            # Note that the database is in iso-8859-1 (German encoding)
            response = HttpResponse(
                content_type='text/csv; charset=ISO-8859-1',
                headers={'Content-Disposition': 'attachment; filename="animal_sound_archive.csv"'},
            )

            # required by Excel!!!
            writer = csv.writer(response, delimiter=';')

            if self._params_empty(params):
                # return empty form
                return 'Warning: no search parameters found'

            # pass the parameters to a query object, run the query
            query = Query(request)
            results = query.run()

            # serialize the results as CSV
            if len(results) > 0:
                writer.writerow(results.values()[0].keys())
                for row in results.values():
                    writer.writerow(row.values())
                return response

            else:
                return 'Warning: empty set'

        except Exception as error:
            logging.exception(error)
            return "Error: ${str(error)}"

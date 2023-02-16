# -*- coding: utf-8 -*-
import logging
from django.http import JsonResponse
from tsa.query.TaxonQuery import TaxonQuery
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication, require_permission

logging.basicConfig(level='INFO')


class TaxonJsonView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Query taxa in the database. Taxa are stored in the System table.

        Example 1:
            http://localhost:8000/search/taxon.json?class=Aves

        The example will return:
        * all the children of class Aves
        * all the other classes in the tree, without children

        Example 2:
            http://localhost:8000/search/taxon.json?class=Aves&ordo=Accipitriformes

        The example will return:
        * all the children of ordo Accipitriformes
        * all the classes in the tree, without children

        Example 3:
            http://localhost:8000/search/taxon.json?class=Aves&ordo=Accipitriformes&familia=Accipitridae

        The example will return:
        * all the children of family 'Accipitridae'
        * all the classes in the tree, without children
        * all the ordo in class Aves, without children

        Returns response in JSON format:
        * If results found: JSON list of children id's.
        * If no parameters are given: returns list of classes
        * If no results: {"Warning": "empty set"}
        """
        try:
            # pass the request to a query handler object, run the query
            query = TaxonQuery(request)
            results = query.run()

            # serialize the results as JSON
            if len(results) > 0:
                return JsonResponse(results, safe=False)
            else:
                return JsonResponse({'Warning': 'empty set'})

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})

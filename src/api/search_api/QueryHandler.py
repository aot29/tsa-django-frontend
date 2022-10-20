# -*- coding: utf-8 -*-
import logging
from search_api.models import Main, Laender
from django.db.models import Q
from django.core.paginator import Paginator

class QueryHandler():
    """
    Construct a query based on GET parameters.
    Any field in the Main model can be queried.

    Returns
    * If results found: A Python list of recordings metadata with all the fields in the Main model.
    * If no results found: An empty Python list
    """

    def __init__(self, params):
        # query parameters
        self.params = params
        # the requested language (default 'deutsch')
        if 'language' in self.params and self.params['language']:
            self.language = self.params['language']
        else:
            self.language = 'deutsch'            
        # a concatenation of filters
        self.filters = Q()
        # list all the fields in the Main model
        self.field_list = [str(entry).split('.')[-1] for entry in Main._meta.get_fields()]
        # pager number of results per page
        self.results_per_page = 0

    def run(self):
        """
        Add filters for given GET parameters.
        Fetch results from database.
        """

        # register all filters, one filter for each model field
        for param_name in self.field_list:
            self._register_filter(param_name, self.filters)

        results = [] 
        # make sure at least one param was set
        # so as not to return the whole database
        if self.filters != Q():            
            # fetch the results
            q_set = Main.objects.filter(self.filters)
            paginator = Paginator(q_set, self.results_per_page)
            page_obj = paginator.get_page(1)

            # cast Django query set to Python list 
            results = list(page_obj.object_list.values()) 
            # set full name of country in either DE or EN
            results = self._set_country(results)

        return page_obj

    def _set_country(self, results):
        """
        Set full name of country in DE and EN, in all results.
        Get the country name from table Laender,
        either 'bundesland' or 'country'.
        """
        
        for result in results:
            q_set = Laender.objects.filter(
                               iso_two_chars=result['country']
                         ).values_list('bundesland', flat=True)
            country_full = list(q_set.values())
            
            if (len(country_full) > 0):
                if self.language == 'english':
                    result['country_full'] = country_full[0]['country']
                else:
                    result['country_full'] = country_full[0]['bundesland']

        return results

    def _register_filter(self, param_name, query):
        """
        Check that param value is correct, 
        create a Q object and 
        concatenate it to filters.
        """
        if param_name in self.params and self.params[param_name]:
            self.filters &= Q(**{param_name:self.params[param_name]})
                
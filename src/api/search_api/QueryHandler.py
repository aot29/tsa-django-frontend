# -*- coding: utf-8 -*-
import logging
from search_api.models import Main, Laender
from django.db.models import Q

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
        # a concatenation of filters
        self.filters = Q()
        # list all the fields in the Main model
        self.field_list = [str(entry).split('.')[-1] for entry in Main._meta.get_fields()]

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
            # cast Django query set to Python list 
            results = list(q_set.values()) 
            # set full name of country in requested language
            # To Do
            #results = self._set_country(results)

        return results

    def _set_country(self, results):
        """
        Set full name of country in requested language in all results.
        """
        if 'language' in self.params and self.params['language']:
            language = self.params['language']
        else:
            language = 'deutsch'

        if (language == 'deutsch'):
            countries = Laender.objects.filter(
                            iso_two_chars=self.params['country']
                        ).values_list('bundesland', flat=True)
        else:
            countries = Laender.objects.filter(
                            iso_two_chars=self.params['country']
                        ).values_list('country', flat=True)
        logging.info(countries)
        logging.info(len(results))

#        for i, result in enumerate(results):
#            result['country'] = countries[i]
        return results

    def _register_filter(self, param_name, query):
        """
        Check that param value is correct, 
        create a Q object and 
        concatenate it to filters.
        """
        if param_name in self.params and self.params[param_name]:
            self.filters &= Q(**{param_name:self.params[param_name]})
                
# -*- coding: utf-8 -*-
import logging
from search_api.models import Main, Laender, System
from django.db.models import Q
from django.core.paginator import Paginator

class QueryHandler():
    """
    Construct a query based on GET parameters.
    Any field in the Main model can be queried.

    Returns
    * If results found: A Django QuerySet of recordings metadata with all the fields in the Main model.
    * If no results found: None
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

    def run(self):
        """
        Add filters for given GET parameters.
        Fetch results from database.
        """
        self._register_all_filters()
        q_set = None
        # make sure at least one param was set
        # so as not to return the whole database
        if self.filters != Q():            
            # fetch the results
            q_set = Main.objects.filter(self.filters)
            
        return q_set

    def _register_all_filters(self):
        # register all filters, one filter for each model field
        for param_name in self.field_list:
            self._register_filter(param_name, self.filters)
        # additional filters for species common names
        if 'Deutscher_Name' in self.params:
            self._register_species_filter('Deutscher_Name', self.filters)
        if 'English_Name' in self.params:
            self._register_species_filter('English_Name', self.filters)

    def _register_species_filter(self, param_name, query):
        """
        Species common names have to be resolved 
        by first querying the System table.
        """
        q_set = System.objects.filter(
            Q(**{param_name.lower():self.params[param_name]})
        ).values_list('artname', flat=True)
        # register a new filter with the resolved species name
        self.filters &= Q(species=q_set[0])
        
    def _register_filter(self, param_name, query):
        """
        Check that param value is correct, 
        create a Q object and 
        concatenate it to filters.
        """
        if param_name in self.params and self.params[param_name]:
            self.filters &= Q(**{param_name:self.params[param_name]})


class PagedQueryHandler(QueryHandler):
    """
    A QueryHandler for paged views. 

    Returns
    * If results found: A Django Paginator of recordings metadata with all the fields in the Main model.
    * If no results found: None
    """

    def __init__(self, params):
        super().__init__(params)
        # pager: page requested
        if 'page' in self.params:
            self.page_number = self.params['page']
        else:
            self.page_number = 1
        # pager: number of results per page
        self.results_per_page = 10

    def run(self):
        """
        Add filters for given GET parameters.
        Fetch results from database.
        """
        self._register_all_filters()
        page_obj = None
        # make sure at least one param was set
        # so as not to return the whole database
        if self.filters != Q():            
            # fetch the results
            q_set = Main.objects.filter(self.filters)
            paginator = Paginator(q_set, self.results_per_page)
            page_obj = paginator.get_page(self.page_number)
            page_obj = self._set_country(page_obj)
            page_obj = self._set_common_name(page_obj)
            
        return page_obj

    def _set_common_name(self, page_obj):
        """
        Set common name of species in DE or EN, in all results.
        Get the common name from table System,
        either 'deutscher_name' or 'english_name'.
        """
        for result in page_obj:
            q_set = System.objects.filter(
                               artname=result.species
                         )
            species_full = list(q_set.values())
            if len(species_full) > 0:
                if self.language == 'english':
                    result.species_full = species_full[0]['english_name']
                else:
                    result.species_full = species_full[0]['deutscher_name']
        return page_obj

    def _set_country(self, results):
        """
        Set full name of country in DE or EN, in all results.
        Get the country name from table Laender,
        either 'bundesland' or 'country'.
        """
        
        for result in results.object_list:
            q_set = Laender.objects.filter(
                               iso_two_chars=result.country
                         ).values_list('bundesland', flat=True)
            country_full = list(q_set.values())
            
            if (len(country_full) > 0):
                if self.language == 'english':
                    result.country_full = country_full[0]['country']
                else:
                    result.country_full = country_full[0]['bundesland']

        return results

                
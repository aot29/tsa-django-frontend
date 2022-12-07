# -*- coding: utf-8 -*-
import logging
from search_api.models import Main
from search_api.tsa.handler.AbstractQueryHandler import AbstractQueryHandler
from django.db.models import Q
from django.core.paginator import Paginator


class QueryHandler(AbstractQueryHandler):
    """
    Construct a query based on GET parameters.
    Any field in the Main model can be queried.

    Returns
    * If results found: A Django QuerySet of recordings metadata with all the fields in the Main model.
    * If no results found: None
    """
    def __init__(self, request):
        self.request = request
               
        # query parameters
        self.params = dict(request.GET.items())

        # the requested order (default by species)
        if 'order_by' in self.params:
            self.order = self.params['order_by'].split('|')
        else:
            self.order = ['species']

        # the requested sorting direction
        if 'sort' in self.params:
            sorts = self.params['sort'].split('|')
            for i,sort in enumerate(sorts):
                if sort == 'desc':
                    self.order[i] = '-' + self.order[i]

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
            # constrain results to allowed recording types
            if 'internal_material' not in self.request.user.get_all_permissions():
                self.filters &= Q(recording_type__in=('w', 'z'))
            # fetch the results
            q_set = Main.objects.filter(self.filters).order_by(*self.order)
            # URL to short mp3 file
            q_set = self._set_short_mp3(q_set)
        return q_set


class DetailsQueryHandler(QueryHandler):
    """
    A QueryHandler for detail views. 

    Returns
    * If results found: A Django QuerySet containing recording metadata with all the fields in the Main model.
    * If no results found: None
    """

    def __init__(self, request):
        super().__init__(request)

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
            page_obj = Main.objects.filter(self.filters)
            page_obj = self._set_country(page_obj)
            page_obj = self._set_common_name(page_obj)
        return page_obj


class MapQueryHandler(QueryHandler):
    """
    A QueryHandler for map views. Filters results with no coordinates.

    Returns
    * If results found: A Django QuerySet containing recording metadata with all the fields in the Main model.
    * If no results found: None
    """
    def __init__(self, request):
        super().__init__(request)

    def run(self):
        """
        Add filters for given GET parameters.
        Fetch results from database.
        """
        # always filter for coords 
        self.params['has_coords'] = 'true'
        self._register_has_coords_filter()
        self._register_all_filters()
        q_set = None
        # make sure at least one param was set
        # so as not to return the whole database
        if self.filters != Q():
            # constrain results to allowed recording types
            if 'internal_material' not in self.request.user.get_all_permissions():
                self.filters &= Q(recording_type__in=('w', 'z'))
            # fetch the results
            q_set = Main.objects.filter(self.filters).order_by(*self.order)
        return q_set


class PagedQueryHandler(QueryHandler):
    """
    A QueryHandler for paged views. 

    Returns
    * If results found: A Django Paginator of recordings metadata with all the fields in the Main model.
    * If no results found: None
    """

    def __init__(self, request):
        super().__init__(request)
        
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
        Overrides method in parent class
        """
        self._register_all_filters()

        page_obj = None
        # make sure at least one param was set
        # so as not to return the whole database
        if self.filters != Q():
            # constrain results to allowed recording types
            if 'internal_material' not in self.request.user.get_all_permissions():
                self.filters &= Q(recording_type__in=('w', 'z'))
            # fetch the results
            q_set = Main.objects.filter(self.filters).order_by(*self.order)
            paginator = Paginator(q_set, self.results_per_page)
            page_obj = paginator.get_page(self.page_number)
            page_obj = self._set_country(page_obj)
            page_obj = self._set_common_name(page_obj)
            # URL to short mp3 file
            page_obj = self._set_short_mp3(page_obj)
            
        return page_obj
                
# -*- coding: utf-8 -*-
import logging
from datetime import datetime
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
            q_set = Main.objects.filter(self.filters).order_by(self.order)
        return q_set

    def _register_all_filters(self):
        #########################################
        # most filters map to model fields

        # one filter for each model field
        for param_name in self.field_list:
            # species latin names
            if param_name == 'species':
                self._register_species_filter()
            # which description field depends on language
            elif param_name == 'description':
                self._register_description_filter()
            # country iso codes are resolved in Laender table
            elif param_name == 'country':
                self._register_country_filter()
            # remaining filters look for fields in Main table
            else:
                self._register_filter(param_name)

        #########################################
        # some filters do not map to model fields, e.g. time ranges, coordinates

        # additional filter for coordinates
        if 'has_coords' in self.params:
            self._register_has_coords_filter()
            
        # additional filters for year ranges
        if 'from_year' in self.params:
            self._register_year_filter()
        if 'to_year' in self.params:
            pass # handled by register_year_filter

        # additional filters for month
        self._register_month_filter()

        # additional filters for start/end dates
        self._register_dates_filter()
        
        # additional filters for species common names
        if 'Deutscher_Name' in self.params:
            self._register_common_name_filter('Deutscher_Name')
        if 'English_Name' in self.params:
            self._register_common_name_filter('English_Name')
            
        # additional filter for taxa from systematics tree
        self._register_taxa_filter()
        
        # additional filters for search on map
        self._register_map_filter()

    def _register_map_filter(self):
        if  'map_sw_lat' in self.params and self.params['map_sw_lat'] != '' and \
            'map_sw_lon' in self.params and \
            'map_ne_lat' in self.params and \
            'map_ne_lon' in self.params:
                self.filters &= Q(latitude__gte=self.params['map_sw_lat']) 
                self.filters &= Q(longitude__gte=self.params['map_sw_lon']) 
                self.filters &= Q(latitude__lte=self.params['map_ne_lat']) 
                self.filters &= Q(longitude__lte=self.params['map_ne_lon']) 

    def _register_taxa_filter(self):
        """
        Taxa from checkboxes in browse systematics
        Single parameter values are in the form level_name, e.g. taxon=class_Actinopterygii 
        There can be multiple values, e.g. taxon=ordo_Gadiformes&taxon=ordo_Siluriformes
        """
        if 'taxon' not in self.params: return
        taxa = self.request.GET.getlist('taxon')
        if taxa == ['']: return
        species = []
        for taxon in taxa:
            level,name = taxon.split('_')
            species.extend(self._get_species_in_taxon(level,name))
        self.filters &= Q(species__in=species)

    def _get_species_in_taxon(self, level, name):
        """
        Returns a list of species latin names in the given taxon.
        Only species in the main table are returned.
        The database doesn't have usable primary keys, so have to bypass the model

        level: a taxonomic level, e.g. "class"
        name: the name of a taxon, e.g. "Actinopterygii"
        """
        from django.db import connection
        species = []

        # make a sql query template for the query, 
        # convert "level" parameter to fields in "system" model
        query_level_tpl = {
            'class': "system.klasse=%(name)s", 
            'ordo': "system.ordo=%(name)s", 
            'familia': "system.familia=%(name)s",  
            'genus': "system.genus=%(name)s", 
            'species': "system.artname=%(name)s"
        }
        if level not in query_level_tpl.keys(): raise Exception('unknown taxon level')
        query_tpl = "select unique(main.species) from system,main where main.species=system.artname and %s and main.recording_type in ('w', 'z')" % query_level_tpl[level]

        # params passed as named parameters, so safe
        with connection.cursor() as cursor:
            cursor.execute(query_tpl, {'name': name})
            results = cursor.fetchall()
        species = [result[0] for result in results]
        return species

    def _register_dates_filter(self):
        date_format = "%d %B %Y"
        if 'start_date' in self.params and self.params['start_date'] != '':
            start_date = datetime.strptime(self.params['start_date'], date_format)
            self.filters &= Q(recording_date__gte=start_date) 
        if 'end_date' in self.params and self.params['end_date'] != '':
            end_date = datetime.strptime(self.params['end_date'], date_format)
            self.filters &= Q(recording_date__lte=end_date)
            self.filters &= Q(recording_date__isnull=False)
    
    def _register_month_filter(self):
        """
        Month (of the year, recurring) ae compared to model field recording_date.
        The month parameter can have multiple values.
        """
        if 'month' in self.params:
            months = self.request.GET.getlist('month')
            if months != ['']:
                self.filters &= Q(recording_date__month__in=months) 
            
        
    def _register_year_filter(self):
        """From year and to year are compared to model field recording_date"""
        if 'from_year' in self.params and 'to_year' in self.params:

            # param from_year is empty
            if self.params['from_year'] != '1900' and self.params['from_year'] != '':
                from_date = datetime(int(self.params['from_year']), 1, 1)
                self.filters &= Q(recording_date__gte=from_date) 
            
            # param to_year is empty
            if self.params['to_year'] != str(datetime.now().year) and self.params['to_year'] != '':
                to_date = datetime(int(self.params['to_year']), 12, 31)
                self.filters &= Q(recording_date__lte=to_date) 

    def _register_has_coords_filter(self):
        """
        Geo coordinates are present.
        """
        if 'has_coords' in self.params and self.params['has_coords'] == 'true':
            self.filters &= Q(latitude__isnull=False) 
            self.filters &= Q(longitude__isnull=False)
        
    def _register_country_filter(self):
        """
        Country names have to be resolved 
        by first querying the Laender table (e.g. 'Deutschland' -> 'DE').
        """
        if 'country' in self.params and self.params['country']:
            # query Laender table for iso 2 char code of country
            # (self.language is set in __init__)
            if self.language == 'deutsch':
                iso_two_chars = Laender.objects.filter(bundesland=self.params['country']).values_list('iso_two_chars', flat=True)[0]
            else:
                # in the Laender table, the country full english name is called 'country'
                iso_two_chars = Laender.objects.filter(country=self.params['country']).values_list('iso_two_chars', flat=True)[0]
                
            # add a filter for the Main table with country iso 2 char code
            # in the Main table, 'country' is the iso 2 char code
            self.filters &= Q(country=iso_two_chars)


    def _register_description_filter(self):
        """
        Description filter searches the description and description_en fields,
        no matter which language is selected, as descriptions are often 
        in one language only.
        """
        if 'description' in self.params:
            if self.language == 'english':
                self.filters &= Q(description_en__icontains=self.params['description'])
            else:
                self.filters &= Q(description_en__icontains=self.params['description'])
        
    def _register_species_filter(self):
        """
        Latin names are passed in the form "Latin name (DE or EN common name)",
        remove the common name part from what has been passed fronm the form
        before registering the filter
        """
        if 'species' in self.params:
            # remove the latin name between (), 
            # e.g. Accipiter gentilis (Habicht) -> Accipiter gentilis
            value = self.params['species'].split('(')[0].strip()
            if 'search_background' in self.params:
                # include background species in the search
                self.filters &= Q(species__icontains=value) | Q(background_species__icontains=value)
            else:
                # search only species in the foreground
                self.filters &= Q(species__icontains=value)

    def _register_common_name_filter(self, param_name):
        """
        Common names are passed in the form "Common name (Latin name)",
        first remove the part between ().
        
        Species common names have to be resolved 
        by querying the System table.
        """
        # remove the latin name between (), 
        # e.g. Habicht (Accipiter gentilis) -> Habicht
        value = self.params[param_name].split('(')[0].strip()
        # get the latin name from the common name
        # param_name is "deutscher_name" or "english_name"
        q_set = System.objects.filter(
            Q(**{param_name.lower():value})
        ).values_list('artname', flat=True)
        # register a new filter with the resolved species name
        self.filters &= Q(species=q_set[0])
        
    def _register_filter(self, param_name):
        """
        Check that param value is correct, 
        create a Q object and 
        concatenate it to filters.
        """
        if param_name in self.params and self.params[param_name]:
            self.filters &= Q(**{param_name + '__icontains':self.params[param_name]})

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
        
        for result in results:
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

    def _set_description(self, results):
        for result in results:
            if self.language == 'deutsch':
                results.description = results.description
            else:
                results.description = results.description_en
        

class DetailsQueryHandler(QueryHandler):
    """
    A QueryHandler for paged views. 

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
            q_set = Main.objects.filter(self.filters).order_by(self.order)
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
            logging.info(self.order)
            q_set = Main.objects.filter(self.filters).order_by(*self.order)
            paginator = Paginator(q_set, self.results_per_page)
            page_obj = paginator.get_page(self.page_number)
            page_obj = self._set_country(page_obj)
            page_obj = self._set_common_name(page_obj)
            
        return page_obj
                
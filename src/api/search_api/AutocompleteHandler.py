# -*- coding: utf-8 -*-
import logging
from search_api.models import Main, System, Laender


class SpeciesAutocompleteHandler():
    """
    Query the 'system' table, columns 'artname', attempt to find entries 
    fitting the string passed to autocomplete. 

    Returns
    * If results found: A django.db.models.query.QuerySet of recordings metadata with all the fields in the Main model.
    * If no results found: An empty django.db.models.query.QuerySet
    """
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if 'species' in self.params and self.params['species'] and len(self.params['species']) >= 3:
            results = System.objects.filter(artname__istartswith=self.params['species']).values_list('artname', flat=True)
        return results
        

class EnglishNameAutocompleteHandler():
    """
    Query the 'system' table, columns 'english_name', attempt to find entries 
    fitting the string passed to autocomplete. 

    Returns
    * If results found: A django.db.models.query.QuerySet of recordings metadata with all the fields in the Main model.
    * If no results found: An empty django.db.models.query.QuerySet
    """
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if 'common_name' in self.params and self.params['common_name'] and len(self.params['common_name']) >= 3:
            results = System.objects.filter(english_name__icontains=self.params['common_name']).values_list('english_name', flat=True)
        return results

        
class GermanNameAutocompleteHandler():
    """
    Query the 'system' table, columns 'deutscher_name', attempt to find entries 
    fitting the string passed to autocomplete. 

    Returns
    * If results found: A django.db.models.query.QuerySet of recordings metadata with all the fields in the Main model.
    * If no results found: An empty django.db.models.query.QuerySet
    """
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if 'common_name' in self.params and self.params['common_name'] and len(self.params['common_name']) >= 3:
            results = System.objects.filter(deutscher_name__icontains=self.params['common_name']).values_list('deutscher_name', flat=True)
        return results
        
class CountriesHandler():
    def __init__(self, params):
        # query parameters
        self.params = params
        
    def run(self):
        """Fetch results from database."""
        results = []
        if self.params['language'] == 'english':
            if 'country' in self.params and self.params['country'] and len(self.params['country']) >= 3:
                results = Laender.objects.filter(country__istartswith=self.params['country']).values_list('country', flat=True)
        elif self.params['language'] == 'deutsch':
            if 'country' in self.params and self.params['country'] and len(self.params['country']) >= 3:
                results = Laender.objects.filter(bundesland__istartswith=self.params['country']).values_list('bundesland', flat=True)
        return results

class StatesHandler():
    def __init__(self, params):
        # query parameters
        self.params = params
        
    def run(self):
        """Fetch results from database."""
        results = []
        if 'state' in self.params and self.params['state'] and len(self.params['state']) >= 3:
            results = Main.objects.filter(state__icontains=self.params['state']).values_list('state', flat=True).distinct()
        return results

class AreasHandler():
    def __init__(self, params):
        # query parameters
        self.params = params
        
    def run(self):
        """Fetch results from database."""
        results = []
        if 'area' in self.params and self.params['area'] and len(self.params['area']) >= 3:
            results = Main.objects.filter(administrative_area__icontains=self.params['area']).values_list('administrative_area', flat=True).distinct()
        return results

class LocalitiesHandler():
    def __init__(self, params):
        # query parameters
        self.params = params
        
    def run(self):
        """Fetch results from database."""
        results = []
        if 'locality' in self.params and self.params['locality'] and len(self.params['locality']) >= 3:
            results = Main.objects.filter(locality__icontains=self.params['locality']).values_list('locality', flat=True).distinct()
        return results
    
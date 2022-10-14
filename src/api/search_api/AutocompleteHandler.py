# -*- coding: utf-8 -*-
import logging
from search_api.models import System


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
        

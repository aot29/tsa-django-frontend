# -*- coding: utf-8 -*-
import logging
from search_api.models import System
from django.db.models import Q

class TaxonHandler():
    """
    Query the System table.
    
    Returns
    * If results found: A QuerySet of the children taxa of the requested taxon.
    * If no results found: An empty QuerySet

    """
    def __init__(self, request):
        # query parameters
        self.params = dict(request.GET.items())

    def run(self):
        """Fetch results from database."""

        # get children of most specific taxon passed in params
        if 'genus' in self.params:
            results = self._get_species(self.params['genus'])
        elif 'familia' in self.params:
            results = self._get_genus(self.params['familia'])
        elif 'ordo' in self.params:
            results = self._get_familia(self.params['ordo'])
        elif 'class' in self.params:
            results = self._get_ordo(self.params['class'])
        else:
            # no taxon param passed, return all classes
            results = self._get_class()
            
        return results
    
    def _get_class(self):
        """Return classes in system table"""
        vals = System.objects.filter(klasse__isnull=False).values('klasse').distinct().order_by('klasse')
        results = {taxon['klasse']:{'children': None} for taxon in vals}
        return results

    def _get_ordo(self, class_name):
        """
        Return from 'system' table
        * all classes and 
        * orders in this class 
        """
        tree = self._get_class()
        vals = System.objects\
                .filter(klasse=class_name, ordo__isnull=False)\
                .values('ordo', 'ordnung_dt_field')\
                .distinct().order_by('ordo')
        results =   {
                        taxon['ordo']:{
                            'children': None, 
                            'de': taxon['ordnung_dt_field']
                        } 
                        for taxon in vals
                    }
        tree[class_name]['children'] = results
        return tree

    def _get_familia(self, order_name):      
        """Return families in this order in system table"""
        class_name = self.params['class']
        tree = self._get_ordo(class_name)
        vals = System.objects\
                .filter(ordo=order_name, familia__isnull=False)\
                .values('familia', 'familie_dt_field', 'familia_en')\
                .distinct().order_by('familia')
        results =   {
                        taxon['familia']:{
                            'children': None, 
                            'de': taxon['familie_dt_field'],
                            'en': taxon['familia_en']
                        } 
                        for taxon in vals
                    }
        tree[class_name]['children'][order_name]['children'] = results
        return tree

    def _get_genus(self, family_name):
        """Return all genus in this family in system table"""
        class_name = self.params['class']
        order_name = self.params['ordo']
        tree = self._get_familia(order_name)
        vals = System.objects\
                .filter(familia=family_name, genus__isnull=False)\
                .values('genus')\
                .distinct().order_by('genus')
        results = {taxon['genus']:{'children': None} for taxon in vals}
        tree[class_name]['children'][order_name]['children'][family_name]['children'] = results
        return tree

    def _get_species(self, genus_name):
        """Return all species in this genus in system table"""
        class_name = self.params['class']
        order_name = self.params['ordo']
        family_name = self.params['familia']
        tree = self._get_genus(family_name)
        vals = System.objects\
                .filter(genus=genus_name, species__isnull=False)\
                .values('species', 'deutscher_name', 'english_name')\
                .distinct().order_by('species')
        results =   {
                        "%s %s" % (genus_name, taxon['species']):{
                            'children': None, 
                            'de': taxon['deutscher_name'],
                            'en': taxon['english_name']
                        } 
                        for taxon in vals
                    }
        tree[class_name]['children'][order_name]['children'][family_name]['children'][genus_name]['children'] = results
        return tree

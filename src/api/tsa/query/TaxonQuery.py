# -*- coding: utf-8 -*-
# import logging
from search_api.models import System
from tsa.query.AbstractQuery import AbstractQuery


class TaxonQuery(AbstractQuery):
    """
    Query the System table.

    Returns
    * If results found: A QuerySet of the children taxa of the requested taxon.
    * If no results found: An empty QuerySet
    """

    def __init__(self, request):
        self.request = request
        # query parameters
        self.params = dict(request.GET.items())

    def run(self):
        """Fetch results from database."""

        # get CHILDREN of most specific taxon passed in params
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

    def _count(self, level, name):
        """
        Counts the number of species recordings under this taxon in the main table
        The database doesn't have usable primary keys, so have to bypass the model

        level is a taxonomical level as in the "system" model, e.g. "class"
        name is the name of a taxon, e.g. "Actinopterygii"
        """
        from django.db import connection
        # make a sql query template for the query,
        # convert "level" parameter to fields in "system" model
        # do not use string replacement here, to prevent sql injection.
        query_level_tpl = {
            'class': "system.klasse=%(name)s",
            'ordo': "system.ordo=%(name)s",
            'familia': "system.familia=%(name)s",
            'genus': "system.genus=%(name)s",
            'species': "system.artname=%(name)s"
        }
        if level not in query_level_tpl.keys():
            raise Exception('unknown taxon level')

        # use raw query here, as keys are missing in original DB
        # constrain results to allowed recording types
        if 'internal_material' not in self.request.user.get_all_permissions():
            query_tpl = """select count(main.unique_identifier)
                from tsa_data.system, tsa_data.main
                where main.species=system.artname
                and %s and main.recording_type not in %s""" % \
                (query_level_tpl[level], self.INTERNAL_MATERIAL_REC_TYPES)
        else:
            query_tpl = """select count(main.unique_identifier)
                from tsa_data.system,tsa_data.main
                where main.species=system.artname and %s""" % query_level_tpl[level]

        with connection.cursor() as cursor:
            cursor.execute(query_tpl, {'name': name})  # using named parameters for safety
            row = cursor.fetchone()
        return row[0]

    def _get_class(self):
        """Return classes in system table"""
        vals = System.objects.using('data')\
            .filter(klasse__isnull=False)\
            .values('klasse').distinct().order_by('klasse')
        for taxon in vals:
            taxon['count'] = self._count("class", taxon['klasse'])

        results = {taxon['klasse']: {
                        'children': None,
                        'count': taxon['count']
                  } for taxon in vals}
        return results

    def _get_ordo(self, class_name):
        """
        Return from 'system' table
        * all classes and
        * orders in this class
        """
        tree = self._get_class()
        vals = System.objects.using('data')\
            .filter(klasse=class_name, ordo__isnull=False)\
            .values('ordo', 'ordnung_dt_field')\
            .distinct().order_by('ordo')
        for taxon in vals:
            taxon['count'] = self._count("ordo", taxon['ordo'])
        results = {
                        taxon['ordo']: {
                            'children': None,
                            'de': taxon['ordnung_dt_field'],
                            'count': taxon['count']
                        }
                        for taxon in vals
                    }
        tree[class_name]['children'] = results
        return tree

    def _get_familia(self, order_name):
        """Return families in this order in system table"""
        class_name = self.params['class']
        tree = self._get_ordo(class_name)
        vals = System.objects.using('data')\
            .filter(ordo=order_name, familia__isnull=False)\
            .values('familia', 'familie_dt_field', 'familia_en')\
            .distinct().order_by('familia')
        for taxon in vals:
            taxon['count'] = self._count("familia", taxon['familia'])
        results = {
                        taxon['familia']: {
                            'children': None,
                            'de': taxon['familie_dt_field'],
                            'en': taxon['familia_en'],
                            'count': taxon['count']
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
        vals = System.objects.using('data')\
            .filter(familia=family_name, genus__isnull=False)\
            .values('genus')\
            .distinct().order_by('genus')
        for taxon in vals:
            taxon['count'] = self._count("genus", taxon['genus'])
        results = {
                taxon['genus']: {
                    'children': None,
                    'count': taxon['count']
                } for taxon in vals}
        tree[class_name]['children'][order_name]['children'][family_name]['children'] = results
        return tree

    def _get_species(self, genus_name):
        """Return all species in this genus in system table"""
        class_name = self.params['class']
        order_name = self.params['ordo']
        family_name = self.params['familia']
        tree = self._get_genus(family_name)
        vals = System.objects.using('data')\
            .filter(genus=genus_name, species__isnull=False)\
            .values('species', 'deutscher_name', 'english_name')\
            .distinct().order_by('species')
        for taxon in vals:
            taxon['count'] = self._count("species", "%s %s" % (genus_name, taxon['species']))
        results = {
                    "%s %s" % (genus_name, taxon['species']): {
                        'children': None,
                        'de': taxon['deutscher_name'],
                        'en': taxon['english_name'],
                        'count': taxon['count']
                    }
                    for taxon in vals
                }
        tree[class_name]['children'][order_name]['children'][family_name]['children'][genus_name]['children'] = results
        return tree

# -*- coding: utf-8 -*-
import logging
from search_api.models import Main, System, Laender
from abc import ABC, abstractmethod
from django.db.models import Q


class AbstractAutocomplete(ABC):
    min_q_length = 3

    def check(self, param_name):
        """Check parameter value"""
        return (param_name in self.params and
                self.params[param_name] and
                len(self.params[param_name]) >= AbstractAutocomplete.min_q_length)

    @abstractmethod
    def run(self):
        raise NotImplementedError


class Species(AbstractAutocomplete):
    """
    Query the 'system' table, columns 'artname', attempt to find entries
    fitting the string passed to autocomplete.

    Returns
    * If results found: A django.db.models.query.QuerySet of recordings metadata
        with all the fields in the Main model.
    * If no results found: An empty django.db.models.query.QuerySet
    """

    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('species'):
            filters = Q(species__icontains=self.params['species'])
            # constrain results to allowed recording types
            if 'internal_material' not in self.params['user'].get_all_permissions():
                filters &= ~Q(recording_type__in=('c', 'd', 'b', 'p', 's'))
            resolved_names =\
                Main.objects.using('data').filter(filters).values_list('species', flat=True).distinct()
            # get the german names of species in the db
            # from the system table, append the common name to the latin name,
            # e.g. "Accipiter gentilis (northern goshawk)"
            results =\
                System.objects.using('data').filter(artname__in=resolved_names).values_list(
                                                                    'deutscher_name', flat=True)
            if 'language' in self.params and self.params['language'] == 'deutsch':
                results = [
                    "%s (%s)" % (result['artname'], result['deutscher_name'])
                    if result['deutscher_name']
                    else result['artname']
                    for result in results.values()
                ]
            else:
                results = [
                    "%s (%s)" % (result['artname'], result['english_name'].capitalize())
                    if result['english_name']
                    else result['artname']
                    for result in results.values()
                ]
        return results


class AbstractCommonName(AbstractAutocomplete):
    def _filter_names(self, latin_names):
        """
        The System table contains all species,
        not only those in the database.
        So those not in the db have to be filtered out.

        latin_names: a QuerySet of latin names corresponding to common name in System table
        Returns: a list of latin names of species in the Main table of the DB
        """
        resolved_names = []
        # check that species is in database
        for latin_name in latin_names:
            r_set = Main.objects.using('data')\
                    .filter(species__istartswith=latin_name)\
                    .values_list('species', flat=True).distinct()
            if len(r_set) > 0:
                resolved_names.append(r_set[0])
        return resolved_names


class EnglishName(AbstractCommonName):
    """
    Query the 'system' table, columns 'english_name', attempt to find entries
    fitting the string passed to autocomplete.

    Returns
    * If results found: A django.db.models.query.QuerySet of recordings metadata
        with all the fields in the Main model.
    * If no results found: An empty django.db.models.query.QuerySet
    """

    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """
        Fetch results from database.
        """
        results = []
        if self.check('common_name'):
            # resolve common name to latin name
            latin_names = System.objects.using('data')\
                            .filter(english_name__icontains=self.params['common_name'])\
                            .values_list('artname', flat=True)
            # filter out names not in db
            resolved_names = self._filter_names(latin_names)
            # get the english names of species in the db
            # from the system table
            results = System.objects.using('data')\
                .filter(artname__in=resolved_names)\
                .values_list('english_name', flat=True)
            results = [
                "%s (%s)" % (result['english_name'].capitalize(), result['artname'])
                for result in results.values()]
        return results


class GermanName(AbstractCommonName):
    """
    Query the 'system' table, columns 'deutscher_name', attempt to find entries
    fitting the string passed to autocomplete.

    Returns
    * If results found: A django.db.models.query.QuerySet of recordings metadata
        with all the fields in the Main model.
    * If no results found: An empty django.db.models.query.QuerySet
    """

    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('common_name'):
            # resolve common name to latin name
            latin_names = System.objects.using('data')\
                .filter(deutscher_name__icontains=self.params['common_name'])\
                .values_list('artname', flat=True)
            # filter out names not in db
            resolved_names = self._filter_names(latin_names)
            # get the german names of species in the db
            # from the system table
            results = System.objects.using('data')\
                .filter(artname__in=resolved_names)\
                .values_list('deutscher_name', flat=True)
            results = [
                "%s (%s)" % (result['deutscher_name'], result['artname'])
                for result in results.values()]
        return results


class Countries(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.params['language'] == 'english':
            if self.check('country'):
                results = Laender.objects.using('data')\
                    .filter(country__icontains=self.params['country'])\
                    .values_list('country', flat=True)
        elif self.params['language'] == 'deutsch':
            if self.check('country'):
                results = Laender.objects.using('data')\
                    .filter(bundesland__icontains=self.params['country'])\
                    .values_list('bundesland', flat=True)
        return results


class States(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('state'):
            results = Main.objects.using('data')\
                .filter(state__icontains=self.params['state'])\
                .values_list('state', flat=True).distinct()
        return results


class Areas(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('administrative_area'):
            results = Main.objects.using('data')\
                .filter(administrative_area__icontains=self.params['administrative_area'])\
                .values_list('administrative_area', flat=True).distinct()
        return results


class Scene(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('scene'):
            results = Main.objects.using('data')\
                .filter(scenic_area__icontains=self.params['scene'])\
                .values_list('scenic_area', flat=True).distinct()
        return results


class Localities(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('locality'):
            results = Main.objects.using('data')\
                .filter(locality__icontains=self.params['locality'])\
                .values_list('locality', flat=True).distinct()
        return results


class Recordist(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('recordist'):
            results = Main.objects.using('data')\
                .filter(author__icontains=self.params['recordist'])\
                .values_list('author', flat=True).distinct()
        return results


class Equipment(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('equipment'):
            results = Main.objects.using('data')\
                .filter(recording_equipment__icontains=self.params['equipment'])\
                .values_list('recording_equipment', flat=True).distinct()
        return results


class Collection(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('collection'):
            results = Main.objects.using('data')\
                .filter(collection__icontains=self.params['collection'])\
                .values_list('collection', flat=True).distinct()
        return results


class Uid(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('unique_identifier'):
            results = Main.objects.using('data')\
                .filter(unique_identifier__icontains=self.params['unique_identifier'])\
                .values_list('unique_identifier', flat=True).distinct()
        return results


class Habitat(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('habitat'):
            results = Main.objects.using('data')\
                .filter(habitat__icontains=self.params['habitat'])\
                .values_list('habitat', flat=True).distinct()
        return results


class SoundType(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        if self.check('sound_type'):
            results = Main.objects.using('data')\
                .filter(sound_type__icontains=self.params['sound_type'])\
                .values_list('sound_type', flat=True).distinct()
        return results


class Tape(AbstractAutocomplete):
    def __init__(self, params):
        # query parameters
        self.params = params

    def run(self):
        """Fetch results from database."""
        results = []
        # combine tape identifier and tape number for checking length
        self.params['tape'] = self.params['tape_identifier'] + self.params['tape_number']
        if self.check('tape'):
            if not self.params['tape_number']:
                # only tape identifier has been requested so far
                results = Main.objects.using('data')\
                    .filter(tape_identifier__istartswith=self.params['tape_identifier'])\
                    .values('tape_identifier', 'tape_number')
            else:
                # tape identifier and number requested
                results = Main.objects.using('data')\
                    .filter(
                        Q(tape_identifier__iexact=self.params['tape_identifier'])
                        & Q(tape_number__istartswith=self.params['tape_number'])
                    ).values('tape_identifier', 'tape_number')
        return results

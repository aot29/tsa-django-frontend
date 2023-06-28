# -*- coding: utf-8 -*-
import logging
from datetime import datetime
from django.db.models import Q
from search_api.models import Laender, System, Main
from tsa.media.MediaResolver import\
    LocalShortResolver, TapeLabelResolver
from abc import ABC, abstractmethod
import re


class AbstractQuery(ABC):
    """Abstract base class for TSA queries."""

    PUBLIC_REC_TYPES = ('w', 'z', 'm', 's')
    INTERNAL_MATERIAL_REC_TYPES = ('t', 'c', 'd', 'b', 'p')
    ALL_REC_TYPES = PUBLIC_REC_TYPES + INTERNAL_MATERIAL_REC_TYPES
    # You'll need to set this in collect/tsa/js/search.js
    # for it to show in the UI.
    STANDARD_ORDER = ['-recording_date', '-collection']

    def __init__(self):
        self.params = None
        self.filters = None

    @abstractmethod
    def run(self):
        raise NotImplementedError

    def _register_all_filters(self):
        self.filters &= self._set_internal_material_filter(self.request.user)

        # list all the fields in the Main model
        self.field_list = self._get_field_list()
        self.field_list.append('tape')

        # most filters map to model fields
        # one filter for each model field
        for param_name in self.field_list:
            # species latin names
            if param_name == 'species':
                self._register_species_filter()
            # which description field depends on language
            elif param_name == 'description':
                self._register_description_filter()
            # notes are handled by the description filter
            elif param_name == 'notes':
                pass
            # country iso codes are resolved in Laender table
            elif param_name == 'country':
                self._register_country_filter()
            # recording types are combined with OR
            elif param_name == 'recording_type':
                self._register_recording_type_filter()
            # licenses are combined with OR
            elif param_name == 'usage_permission':
                self._register_license_filter()
            elif param_name == 'unique_identifier':
                self._register_unique_identifier_filter()
            elif param_name == 'tape':
                self._register_tape_filter()
            elif param_name == 'basket':
                self._register_basket_filter()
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
            pass  # handled by register_year_filter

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

        # additional filter for do not show records without downloadable file
        self._register_show_entries_without_files_filter()

    def _set_internal_material_filter(self, user):
        """
        Constrain results to allowed recording types
        according to user permissions
        """
        if 'internal_material' not in user.get_all_permissions():
            return ~Q(recording_type__in=self.INTERNAL_MATERIAL_REC_TYPES)
        else:
            return Q(recording_type__in=self.ALL_REC_TYPES)

    def _register_show_entries_without_files_filter(self):
        """
        By default, do not return entries without files.
        """
        if "show_not_downloadable" not in self.params \
                or self.params["show_not_downloadable"] == 'false':
            self.filters &= Q(filename__isnull=False)

    def _get_field_list(self):
        """
        List all the fields in the Main model
        Returns list of field names
        """
        # return sorted([str(entry).split('.')[-1] for entry in Main._meta.get_fields()])
        return [str(entry).split('.')[-1] for entry in Main._meta.get_fields()]

    def _set_tape_label_pdf(self, page_obj):
        """Set the value of has_tape_label."""
        for result in page_obj:
            _, result.tape_label, _ = TapeLabelResolver.resolve(result)
        return page_obj

    def _set_short_mp3(self, q_set):
        """
        Get the URL to the short MP3 preview, as used by the online mp3 player,
        add it to the query set.

        Return:
            path to local short mp3 file is present,
            else url to portal,
            else url to long file encoded as mp3,
            else None
        """
        for result in q_set:
            # attemp local media (directory SHORTS set in .env)
            result.short_url = None
            try:
                _, _, download_length_mp3 = LocalShortResolver.resolve(result)
                if download_length_mp3 > 0:
                    result.short_url = "/download_short.mp3?unique_identifier=%s" % result.unique_identifier
            except (TypeError):
                # no URL found
                continue


            # attempt URL in portal
            # result.short_url = PortalShortResolver.resolve(result)
            # if result.short_url:
            #    continue

            # attempt long file as mp3
            # full_path, download_filename, download_length = FileResolver.resolve([result])
            # if full_path:
            #    result.short_url = '/download.mp3?unique_identifier=%s' % result.unique_identifier
            #    continue


        return q_set

    def _register_map_filter(self):
        """Coordinates of the map area displayed"""
        if 'map_sw_lat' in self.params\
                and self.params['map_sw_lat'] != ''\
                and 'map_sw_lon' in self.params\
                and 'map_ne_lat' in self.params\
                and 'map_ne_lon' in self.params:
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
        if 'taxon' not in self.params:
            return
        taxa = self.request.GET.getlist('taxon')
        if taxa == ['']:
            return
        species = []
        for taxon in taxa:
            level, name = taxon.split('_')
            species.extend(self._get_species_in_taxon(level, name))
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
        if level not in query_level_tpl.keys():
            raise Exception('unknown taxon level')
        query_tpl = """
            select unique(main.species) from tsa_data.system,tsa_data.main
            where main.species=system.artname
            and %s and main.recording_type not in %s""" % \
            (query_level_tpl[level], self.INTERNAL_MATERIAL_REC_TYPES)

        # params passed as named parameters, so safe
        with connection.cursor() as cursor:
            cursor.execute(query_tpl, {'name': name})
            results = cursor.fetchall()
        species = [result[0] for result in results]
        return species

    def _register_recording_type_filter(self):
        """
        Recording types are combined with OR.
        Note that some types are filtered out according to permission
        tsa_user_data.user_permissions.internal_material
        """
        if 'recording_type' in self.params:
            types = self.request.GET.getlist('recording_type')
            if types != ['']:
                self.filters &= Q(recording_type__in=types)

    def _register_license_filter(self):
        """
        Licenses ("usage_permission") are combined with OR.
        """
        if 'usage_permission' in self.params:
            licenses = self.request.GET.getlist('usage_permission')
            if licenses != ['']:
                self.filters &= Q(usage_permission__in=licenses)

    def _register_dates_filter(self):
        date_format = "%d %B %Y"
        if 'start_date' in self.params and self.params['start_date'] != '':
            start_date = datetime.strptime(self.params['start_date'], date_format)
            self.filters &= Q(recording_date__gte=start_date)
        if 'end_date' in self.params and self.params['end_date'] != '':
            end_date = datetime.strptime(self.params['end_date'], date_format)
            self.filters &= Q(recording_date__lte=end_date)

    def _register_month_filter(self):
        """
        Month (of the year, recurring) compared to model field recording_date.
        The month parameter can have multiple values.
        """
        if 'month' in self.params:
            months = self.request.GET.getlist('month')
            if months != ['']:
                self.filters &= Q(recording_date__month__in=months)

    def _register_year_filter(self):
        """From year and to year are compared to model field recording_date"""
        YEAR_MIN = 1900
        if ('from_year' in self.params
                and self.params['from_year'] != ''
                and self.params['from_year'] != str(YEAR_MIN)):
            from_date = datetime(YEAR_MIN, 1, 1)
            # param from_year is not empty
            from_date = datetime(int(self.params['from_year']), 1, 1)
            self.filters &= Q(recording_date__gte=from_date)

        if ('to_year' in self.params
            and self.params['to_year'] != ''
            and self.params['to_year'] != str(datetime.now().year)
            ):
            # param to_year is not empty
            to_date = datetime(int(self.params['to_year']), 12, 31)
            self.filters &= Q(recording_date__lte=to_date)
            self.filters &= Q(recording_date__gte=datetime(YEAR_MIN, 1, 1))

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
            try:
                # query Laender table for iso 2 char code of country
                # (self.language is set in __init__)
                if self.language == 'deutsch':
                    # country is stored in column Bundesland in German.
                    iso_two_chars = Laender.objects.using('data').filter(
                        bundesland=self.params['country'])\
                        .values_list('iso_two_chars', flat=True)[0]
                else:
                    # in the Laender table, the country full english name is called 'country'
                    iso_two_chars = Laender.objects.using('data').filter(
                        country=self.params['country'])\
                        .values_list('iso_two_chars', flat=True)[0]

                # add a filter for the Main table with country iso 2 char code
                # in the Main table, 'country' is the iso 2 char code
                self.filters &= Q(country=iso_two_chars)

            except Exception:
                logging.info('Skippping country %s' % self.params['country'])
                raise Exception('Invalid search parameter country')

    def _register_description_filter(self):
        """
        Description filter searches the description and description_en fields,
        no matter which language is selected, as descriptions are often
        in one language only.
        """
        if 'description' in self.params and self.params['description']:
            if 'notes' in self.params and self.params['notes']:
                self.filters &=\
                    Q(description__icontains=self.params['description']) |\
                    Q(description_en__icontains=self.params['description']) |\
                    Q(notes__icontains=self.params['notes'])
            else:
                self.filters &=\
                    Q(description__icontains=self.params['description']) |\
                    Q(description_en__icontains=self.params['description'])
        else:
            if 'notes' in self.params and self.params['notes']:
                self.filters &= Q(notes__icontains=self.params['notes'])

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
            if 'search_background' in self.params and self.params['search_background'] != '':
                # include background species in the search
                self.filters &= Q(species__icontains=value)\
                    | Q(background_species__icontains=value)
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
        q_set = System.objects.using('data').filter(
            Q(**{param_name.lower(): value})
        ).values_list('artname', flat=True)
        # register a new filter with the resolved species name
        if len(q_set) > 0:
            latin_name = q_set[0]

            if 'search_background' in self.params:
                # include background species in the search
                self.filters &= Q(species__icontains=latin_name)\
                    | Q(background_species__icontains=latin_name)
            else:
                # search only species in the foreground
                self.filters &= Q(species__icontains=latin_name)
        else:
            self.filters &= Q(species=None)

    def _register_unique_identifier_filter(self):
        if 'unique_identifier' in self.params\
                and self.params['unique_identifier']\
                and self.params['unique_identifier'] != 'null':
            self.filters &= Q(unique_identifier__icontains=self.params['unique_identifier'])

    def _register_tape_filter(self):
        if 'tape' in self.params\
                and self.params['tape']\
                and self.params['tape'] != 'null':
            # split tape name into tape identifier and number
            # e.g. V1987 into ('V', 1987)
            pattern = re.compile("(\D+)(\d*)") #  noqa
            match = pattern.match(self.params['tape'])
            if match and match.groups():
                self.filters &=\
                    Q(tape_identifier__iexact=match.groups()[0])\
                    & Q(tape_number=match.groups()[1])

    def _register_basket_filter(self):
        if 'basket' in self.params\
                and self.params['basket']\
                and self.params['basket'] != 'null':
            basket = self.params['basket'].split(',')
            self.filters &= Q(unique_identifier__in=basket)

    def _register_filter(self, param_name):
        """
        Check that param value is correct,
        create a Q object and
        concatenate it to filters.
        """
        if param_name in self.params and self.params[param_name]:
            self.filters &= Q(**{param_name + '__icontains': self.params[param_name]})

    def _set_common_name(self, page_obj):
        """
        Set common name of species in DE or EN, in all results.
        Get the common name from table System,
        either 'deutscher_name' or 'english_name'.
        """
        for result in page_obj:
            q_set = System.objects.using('data').filter(artname=result.species)
            species_full = list(q_set.values())

            if len(species_full) > 0:
                if self.language == 'english':
                    if species_full[0]['english_name']:
                        result.species_full = species_full[0]['english_name'].capitalize()
                else:
                    if species_full[0]['deutscher_name']:
                        result.species_full = species_full[0]['deutscher_name']
        return page_obj

    def _set_country(self, results):
        """
        Set full name of country in DE or EN, in all results.
        Get the country name from table Laender,
        either 'bundesland' or 'country'.
        """
        for result in results:
            if result.country == '':
                continue
            q_set = Laender.objects.using('data').filter(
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

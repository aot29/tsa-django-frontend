# -*- coding: utf-8 -*-
import logging
from django.http import JsonResponse
import tsa.query.Autocomplete as autocomplete
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication, require_permission
import re

class SpeciesView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Query the animal species in the database.

        Example: Query the species in the database for latin names containing 'accipiter'
            http://localhost:8000/autocomplete/species.json?q=accipiter&field=species&language=english

        Parameters
        * q: query string
        * field: 'species' (query latin name) or 'common_name'
            (query species name in given language)
        * language: 'english' or 'deutsch'
        Return a JSON list.
        * When querying for 'species', returns a list of latin names
            followed by the common name in the requested language,
            e.g. "Accipiter gentilis (Northern Goshawk)"
        * When queriying for 'common_name', returns a list of common names
            in the requested language followed by the latin name in parentheses,
            e.g. "Northern Goshawk (Accipiter gentilis)"
        """
        try:
            # which field is requested by the autocomplete
            field = request.GET['field']

            # put requested unique_id in the params dict
            # (the query key passed by bootstrap
            # for autocomplete is always named 'q')

            # species latin name was requested
            if field == 'species':
                params = dict({
                        'species': request.GET['q'],
                        'language': request.GET['language'],
                        'user': request.user
                    })
                # pass the parameters to a query handler object, run the query
                query = autocomplete.Species(params)

            # species common name was requested
            elif field == 'common_name':
                params = dict({'common_name': request.GET['q']})
                language = request.GET['language']

                # instantiate handler according to language
                if language == 'english':
                    query = autocomplete.EnglishName(params)
                elif language == 'deutsch':
                    query = autocomplete.GermanName(params)
                else:
                    raise Exception('unknown language requested')

            # pass the parameters to a query handler object, run the query
            results = query.run()

            # serialize the results as JSON
            if len(results) > 0:
                return JsonResponse(list(results), safe=False)
            else:
                return JsonResponse({'Warning': 'empty set'})

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class CountriesView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search countries (or regions)
        in the "Laender" table of the database.

        Example:
            http://localhost:8000/autocomplete/countries.json?q=ger&language=english

        Return a JSON list.
        """
        try:
            params = dict({
                    'country': request.GET['q'],
                    'language': request.GET['language']
                })

            query = autocomplete.Countries(params)
            results = query.run()
            return JsonResponse(list(results), safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class StatesView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search states (or regions)
        in the "Main" table of the database (not in the "Laender" table).
        State names are not translated.

        Example:
            http://localhost:8000/autocomplete/states.json?q=canar

        Return a JSON list.
        """
        try:
            params = dict({
                    'state': request.GET['q']
                })

            query = autocomplete.States(params)
            results = query.run()
            return JsonResponse(list(results), safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class AreasView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search administrative areas
        in the "Main" table of the database (not in the "Laender" table).
        Administrative area names are not translated.

        Example:
            http://localhost:8000/autocomplete/areas.json?q=berlin

        Return a JSON list.
        """
        try:
            params = dict({
                    'administrative_area': request.GET['q']
                })

            query = autocomplete.Areas(params)
            results = query.run()
            return JsonResponse(list(results), safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class ScenesView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search scenic areas
        in the "Main" table of the database (not in the "Laender" table).
        Scenic area names are not translated.

        Example:
            http://localhost:8000/autocomplete/scenes.json?q=pyr

        Return a JSON list.
        """
        try:
            params = dict({
                    'scene': request.GET['q']
                })

            query = autocomplete.Scene(params)
            results = query.run()
            return JsonResponse(list(results), safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class LocalitiesView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search localities
        in the "Main" table of the database (not in the "Laender" table).
        Locality names are not translated.

        Example:
            http://localhost:8000/autocomplete/localities.json?q=isla

        Return a JSON list.
        """
        try:
            params = dict({
                    'locality': request.GET['q']
                })

            query = autocomplete.Localities(params)
            results = query.run()
            return JsonResponse(list(results), safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class RecordistView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search recordists (authors / persons) in the "Main" table of the database

        Example:
            http://localhost:8000/autocomplete/recordist.json?q=att

        Return a JSON list.
        """
        try:
            params = dict({
                    'recordist': request.GET['q']
                })

            query = autocomplete.Recordist(params)
            results = query.run()
            return JsonResponse(list(results), safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class EquipmentView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search recording equipment in the "Main" table of the database

        Example:
            http://localhost:8000/autocomplete/equipment.json?q=nag

        Return a JSON list.
        """
        try:
            params = dict({
                    'equipment': request.GET['q']
                })

            query = autocomplete.Equipment(params)
            results = query.run()
            return JsonResponse(list(results), safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class CollectionView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search collection (acronyms) in the "Main" table of the database

        Example:
            http://localhost:8000/autocomplete/collection.json?q=orn

        Return a JSON list.
        """
        try:
            params = dict({
                    'collection': request.GET['q']
                })

            query = autocomplete.Collection(params)
            results = query.run()
            return JsonResponse(list(results), safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class UidView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search unique_identifiers in the "Main" table of the database

        Example:
            http://localhost:8000/autocomplete/uid.json?q=FRA

        Return a JSON list.
        """
        try:
            params = dict({
                    'unique_identifier': request.GET['q']
                })

            query = autocomplete.Uid(params)
            results = query.run()
            return JsonResponse(list(results), safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class HabitatsView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search habitat in the "Main" table of the database

        Example:
            http://localhost:8000/autocomplete/habitats.json?q=woo

        Return a JSON list.
        """
        try:
            params = dict({
                    'habitat': request.GET['q']
                })

            query = autocomplete.Habitat(params)
            results = query.run()
            return JsonResponse(list(results), safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class SoundTypesView(TSAView):

#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search sound_type in the "Main" table of the database

        Example:
            http://localhost:8000/autocomplete/sound_types.json?q=call

        Return a JSON list.
        """
        try:
            params = dict({
                    'sound_type': request.GET['q']
                })

            query = autocomplete.SoundType(params)
            results = query.run()
            # call types will be refactored, but for now
            # each database entry is a strings that may contain several calls,
            # hence the additional filtering here
            call_list = []
            for result in results:
                for item in result.split(','):
                    item = item.strip().lower()
                    if item and params['sound_type'] in item:
                        call_list.append(item)
            call_list = set(call_list)

            return JsonResponse(list(call_list), safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})


class TapesView(TSAView):
#    @require_authentication
#    @require_permission('search')
    def get(self, request):
        """
        Search tape identifier and number in the "Main" table of the database

        Example:
            http://localhost:8000/autocomplete/tapes.json?q=V19

        Return a JSON list.
        """
        try:
            # split tape name into tape identifier and number
            # e.g. V1987 into ('V', 1987)
            pattern = re.compile("(\D+)(\d*)") #  noqa
            match = pattern.match(request.GET['q'])

            if match and match.groups():
                params = dict({
                            'tape_identifier': match.groups()[0],
                            'tape_number': match.groups()[1]
                        })
                query = autocomplete.Tape(params)
                results = query.run()

                tapes = []
                for result in results:
                    if 'tape_number' not in result:
                        tapes.append(result['tape_identifier'])
                    else:
                        tapes.append(
                            '%s%d' % (result['tape_identifier'], result['tape_number'])
                        )
                tapes = sorted(set(tapes))
                return JsonResponse(list(tapes), safe=False)
            else:
                return JsonResponse([], safe=False)

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': str(error)})

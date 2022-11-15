# -*- coding: utf-8 -*-
from django.urls import path
from search_api.views_json import query_json, showdetails_json
from search_api.views import query_html, showdetails_html, map_html
from search_api.autocomplete import species, countries, states, areas, scenes, localities
from search_api.autocomplete import recordist, equipment, collection, habitats, sound_types, uid
from search_api.views_csv import query_csv
from search_api.views_geo import geo_kml, geo_json
from search_api.taxon import taxon_json

urlpatterns = [
    path('query.json', query_json),
    path('showdetails.json', showdetails_json),
    path('showdetails.html', showdetails_html),
    path('query.html', query_html),
    path('map.html', map_html),
    path('species.json', species),
    path('countries.json', countries),
    path('states.json', states),
    path('areas.json', areas),
    path('scenes.json', scenes),
    path('localities.json', localities),
    path('recordist.json', recordist),
    path('equipment.json', equipment),
    path('collection.json', collection),
    path('uid.json', uid),
    path('habitats.json', habitats),
    path('sound_types.json', sound_types),
    path('query.csv', query_csv),
    path('taxon.json', taxon_json),
    path('geo.kml', geo_kml),
    path('geo.json', geo_json),
]

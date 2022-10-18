# -*- coding: utf-8 -*-
from django.urls import path
from search_api.views import query_json, showdetails_json, query_html
from search_api.autocomplete import species, countries, states, areas, scenes, localities
from search_api.autocomplete import recordist, equipment, collection, habitats, sound_types

urlpatterns = [
    path('query.json', query_json),
    path('showdetails.json', showdetails_json),
    path('query.html', query_html),
    path('species.json', species),
    path('countries.json', countries),
    path('states.json', states),
    path('areas.json', areas),
    path('scenes.json', scenes),
    path('localities.json', localities),
    path('recordist.json', recordist),
    path('equipment.json', equipment),
    path('collection.json', collection),
    path('habitats.json', habitats),
    path('sound_types.json', sound_types),
]

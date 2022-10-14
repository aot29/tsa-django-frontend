# -*- coding: utf-8 -*-
from django.urls import path
from search_api.views import query_json, showdetails_json, query_html
from search_api.autocomplete import species, countries, states, areas, localities

urlpatterns = [
    path('query.json', query_json),
    path('showdetails.json', showdetails_json),
    path('query.html', query_html),
    path('species.json', species),
    path('countries.json', countries),
    path('states.json', states),
    path('areas.json', areas),
    path('localities.json', localities),
]

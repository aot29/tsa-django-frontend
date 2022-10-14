# -*- coding: utf-8 -*-
from django.urls import path
from search_api.views import query_json, showdetails_json, query_html
from search_api.autocomplete import autocomplete, countries

urlpatterns = [
    path('query.json', query_json),
    path('showdetails.json', showdetails_json),
    path('query.html', query_html),
    path('autocomplete.json', autocomplete),
    path('countries.json', countries)
]

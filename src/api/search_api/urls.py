# -*- coding: utf-8 -*-
from django.urls import path
from search_api.views import query, showdetails

urlpatterns = [
    path('query.json', query),
    path('showdetails.json', showdetails),
]

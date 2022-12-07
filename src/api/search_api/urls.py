# -*- coding: utf-8 -*-
from django.urls import path
from .tsa.query.views_json import QueryJsonView, DetailsJsonView
from .tsa.query.views import QueryView, DetailsView, MapView
from .tsa.query.views_csv import QueryCsvView
from .tsa.query.views_geo import GeoKmlView, GeoJsonView
from .tsa.taxon.TaxonJsonView import TaxonJsonView
from .tsa.error.views import Error403View
from .tsa.download.views_audio import DownloadWav

urlpatterns = [
    path('', QueryView.as_view()),
    path('query.json', QueryJsonView.as_view()),
    path('showdetails.json', DetailsJsonView.as_view()),
    path('showdetails.html', DetailsView.as_view()),
    path('query.html', QueryView.as_view()),
    path('map.html', MapView.as_view()),
    path('query.csv', QueryCsvView.as_view()),
    path('taxon.json', TaxonJsonView.as_view()),
    path('geo.kml', GeoKmlView.as_view()),
    path('geo.json', GeoJsonView.as_view()),
    path('error403.html', Error403View.as_view()),
    path('download.wav', DownloadWav.as_view()),
]

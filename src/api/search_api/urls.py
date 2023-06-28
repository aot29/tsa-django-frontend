# -*- coding: utf-8 -*-
from django.urls import path
from tsa.view.json import QueryJsonView, DetailsJsonView, FieldListJsonView
from tsa.view.portal import AllJsonView
from tsa.view.html import QueryView, DetailsView
from tsa.view.map import MapView
from tsa.view.csv import CsvView
from tsa.view.geo import GeoKmlView, GeoJsonView
from tsa.view.taxon import TaxonJsonView
from tsa.view.error import Error403View
from tsa.view.download import DownloadWav, DownloadMp3, DownloadFlac, DownloadLowWav, DownloadPdf, DownloadShortWav, DownloadShortMp3
from tsa.view.autocomplete import \
    SpeciesView, CountriesView, StatesView, AreasView, ScenesView, \
    LocalitiesView, RecordistView, EquipmentView, CollectionView, \
    HabitatsView, SoundTypesView, UidView, TapesView
from tsa.view.doc import DocView
from django.views.generic import RedirectView
from tsa.view.basket import BasketView
from tsa.view.preferences import BasketJson, SettingsJson

urlpatterns = [
    # search (html/json with content-negociation)
    path('', QueryView.as_view()),
    path('webinterface/', QueryView.as_view()),
    path('webinterface/query.html', QueryView.as_view()),
    path('webinterface/showdetails.html', DetailsView.as_view()),
    path('field_list.json', FieldListJsonView.as_view()),
    path('showdetails.json', DetailsJsonView.as_view()),
    path('showdetails.html', DetailsView.as_view()),
    path('query.html', QueryView.as_view()),
    path('map.html', MapView.as_view()),
    path('query.csv', CsvView.as_view()),
    path('query.json', QueryJsonView.as_view()),
    path('taxon.json', TaxonJsonView.as_view()),
    path('geo.kml', GeoKmlView.as_view()),
    path('geo.json', GeoJsonView.as_view()),
    path('error403.html', Error403View.as_view()),

    # download
    path('download.wav', DownloadWav.as_view()),
    path('download_short.wav', DownloadShortWav.as_view()),
    path('download_short.mp3', DownloadShortMp3.as_view()),
    path('download_low.wav', DownloadLowWav.as_view()),
    path('download.mp3', DownloadMp3.as_view()),
    path('download.flac', DownloadFlac.as_view()),
    path('download.pdf', DownloadPdf.as_view()),
    path('basket.html', BasketView.as_view()),
    path('basket.json', BasketJson.as_view()),
    path('settings.json', SettingsJson.as_view()),
    path('all.json', AllJsonView.as_view()),

    # autocomplete
    path('species.json', SpeciesView.as_view()),
    path('countries.json', CountriesView.as_view()),
    path('states.json', StatesView.as_view()),
    path('areas.json', AreasView.as_view()),
    path('scenes.json', ScenesView.as_view()),
    path('localities.json', LocalitiesView.as_view()),
    path('recordist.json', RecordistView.as_view()),
    path('equipment.json', EquipmentView.as_view()),
    path('collection.json', CollectionView.as_view()),
    path('uid.json', UidView.as_view()),
    path('habitats.json', HabitatsView.as_view()),
    path('sound_types.json', SoundTypesView.as_view()),
    path('tapes.json', TapesView.as_view()),
    path('api.doc', DocView.as_view()),

    # redirect old URLs to new ones
    path('webinterface/contents/', RedirectView.as_view(url='/search/query.html')),
    path('webinterface/contents/index.php', RedirectView.as_view(url='/search/query.html')),
    path('webinterface/contents/searchtext.php', RedirectView.as_view(url='/search/query.html')),
    path('webinterface/contents/treebrowser.php', RedirectView.as_view(url='/search/query.html')),
    path('webinterface/contents/querytext.php', RedirectView.as_view(url='/search/query.html')),
    path('webinterface/contents/showdetails.php', DetailsView.as_view())
]

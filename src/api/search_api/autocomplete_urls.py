# -*- coding: utf-8 -*-
from django.urls import path
from search_api.autocomplete import \
    SpeciesView, CountriesView, StatesView, AreasView, ScenesView, \
    LocalitiesView, RecordistView, EquipmentView, CollectionView, \
    HabitatsView, SoundTypesView, UidView

urlpatterns = [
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
]
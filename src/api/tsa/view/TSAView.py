# -*- coding: utf-8 -*-
from django.views import View
#import logging
from datetime import datetime
from abc import ABC, abstractmethod
from api.user_models import UserPreferences, Users
import os


class TSAView(View, ABC):
    """Abstract base class for TSA views."""

    # which fields to return if none specified in the GET request
    default_fields = ['species', 'locality', 'duration', 'recording_date',
                      'description', 'sound_type', 'usage_permission']

    @abstractmethod
    def get(self, request):
        raise NotImplementedError

    def _params_empty(self, params):
        """
        Checks if params is empty or contains no values.
        params: dict
        returns: bool
        """
        is_empty = True
        if not params or len(params) == 0:
            is_empty = True

        for key, val in params.items():
            # ignore these parameters when checking for empty parameter string
            if key in ['show', 'language', 'search_background', 'order_by',
                       'sort', 'results_per_page', 'map_max',
                       'prev_of', 'next_of', 'edit_search', 'requested',
                       'show_not_downloadable', 'page']:
                continue
            elif key == 'from_year' and params['from_year'] == '1900':
                continue
            elif key == 'to_year' and params['to_year'] == str(datetime.now().year):
                continue

            if len(val) > 0:
                is_empty = False
                break
        return is_empty

    def _prepare_context(self, request):
        """ get a set of permission names, used in template for menus etc."""
        context = {}

        # user permissions
        context['username'] = request.user.username
        context['permissions'] = request.user.get_all_permissions()
        context['authenticated'] = request.user.is_authenticated

        # URL path (used in results_table template), including query
        context['path'] = request.get_full_path()

        # GET or POST parameters
        params = dict(request.GET.items()) | dict(request.POST.items())
        # requested or default language
        if 'language' in request.GET and request.GET['language']:
            context['language'] = request.GET['language']
        else:
            context['language'] = 'deutsch'
        # sorting and order
        if 'order_by' in params:
            context['order_by'] = params['order_by']
        if 'sort' in params:
            context['sort'] = params['sort']

        context['max_downloads'] = 0  # 0 stands for unlimited downloads
        if ('MAX_DOWNLOADS' in os.environ) \
                and not request.user.has_perm("unlimited_downloads"):
            context['max_downloads'] = int(os.environ['MAX_DOWNLOADS'])
        return context, params

    def _get_tsa_user(self, request):
        """get the TSA user_id from the username
        (which is not the same as the Django user_id)
        param request: Django request object
        return: Django object
        """
        if Users.objects.using('user').filter(user_name=request.user.username).exists():
            return Users.objects.using('user').get(user_name=request.user.username)
        else:
            return None

    def _user_preferences_exists(self, tsa_user):
        """
        Checks whether the user already has a basket.
        param tsa_user: Django object, obtained from self._get_tsa_user(request)
        """
        if tsa_user:
            return UserPreferences.objects.using('user').filter(user_id=tsa_user.user_id).exists()

    def _get_user_preferences(self, tsa_user):
        """
        Returns the contents of the user basket.
        Check first if the basket esists.
        param tsa_user: Django object, obtained from self._get_tsa_user(request)
        return: Django object
        raises: exception if basket does not exist
        """
        return UserPreferences.objects.using('user').get(user_id=tsa_user.user_id)

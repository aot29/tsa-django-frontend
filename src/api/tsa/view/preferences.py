# -*- coding: utf-8 -*-
import logging
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication
from django.http import JsonResponse
import json
from api.user_models import UserPreferences, Users
from abc import abstractmethod


class Preferences(TSAView):
    @abstractmethod
    def get(self, request):
        raise NotImplementedError

    @abstractmethod
    def post(self, request):
        raise NotImplementedError

    def _get_tsa_user(self, request):
        """get the TSA user_id from the username
        (which is not the same as the Django user_id)
        param request: Django request object
        return: Django object
        """
        return Users.objects.using('user').get(user_name=request.user.username)

    def _user_preferences_exists(self, tsa_user):
        """
        Checks whether the user already has a basket.
        param tsa_user: Django object, obtained from self._get_tsa_user(request)
        """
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


class SettingsJson(Preferences):
    """
    Save and read the user settings (logged-in users only)
    see https://code.naturkundemuseum.berlin/db-devel/tsa/-/wikis/Basket-and-user-preferences
    """
    @require_authentication
    def get(self, request):
        """
        Read the settings: result fields (i.e. columns in the results table)
        Returns 'error':
            * when not authenticated
        """
        context, params = self._prepare_context(request)
        try:
            tsa_user = self._get_tsa_user(request)
            if self._user_preferences_exists(tsa_user):
                user_preferences = self._get_user_preferences(tsa_user)
                # the stored value for "show_not_downloadable" was requested
                if 'get' in params and params['get'] == 'show_not_downloadable':
                    logging.error("========= 65")
                    show_not_downloadable = user_preferences.show_not_downloadable
                    logging.error(user_preferences.show_not_downloadable)
                    if (not show_not_downloadable):
                        show_not_downloadable = False
                    return JsonResponse(
                        {'show_not_downloadable': show_not_downloadable}
                    )
                # no value was explicitly requested, return the names of the columns
                # to display in the search results and basket
                else:
                    result_fields = user_preferences.result_fields
                    if (not result_fields):
                        result_fields = "[]"
                    return JsonResponse(
                        {'result_fields': result_fields}
                    )

            else:
                return JsonResponse({'result_fields': None})

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': 'server_error'})

    @require_authentication
    def post(self, request):
        """
        Save the settings
        Returns true when save succeeded.
        Returns 'error' when:
            * when not authenticated
        """
        context, params = self._prepare_context(request)
        try:
            tsa_user = self._get_tsa_user(request)
            if 'clear' in params and params['clear'] == 'true':
                self._clear_settings(tsa_user)
            if 'show_not_downloadable' in params:
                self._save_show_not_downloadable(tsa_user, params)
            elif 'contents' in params:
                self._save_settings(tsa_user, params)

            return JsonResponse({'Response': True})

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Response': False, 'Error': 'server_error'})

    def _create_user_preferences(tsa_user):
        """
        Create a preferences entry for this user.
        Check if it didn't exist already before calling this method.
        """
        UserPreferences(
            user_id=tsa_user.user_id
        ).save()

    def _save_show_not_downloadable(self, tsa_user, params):
        """
        Save the value of the "Display entries without downloadable file" checkbox
        """
        # create a preferences entry for this user, if it didn't exist already
        if not self._user_preferences_exists(tsa_user):
            self._create_user_preferences(tsa_user)

        # update existing settings
        user_preferences = UserPreferences.objects.using('user').get(user_id=tsa_user.user_id)
        user_preferences.show_not_downloadable = params['show_not_downloadable'] == "true"
        user_preferences.save()


    def _save_settings(self, tsa_user, params):
        """
        Save settings, create preferences entry for this user if it doen't exist
        """
        # create a preferences entry for this user, if it didn't exist already
        if not self._user_preferences_exists(tsa_user):
            self._create_user_preferences(tsa_user)

        # update existing settings
        user_preferences = UserPreferences.objects.using('user').get(user_id=tsa_user.user_id)
        user_preferences.result_fields = params['contents']
        user_preferences.save()

    def _clear_settings(self, tsa_user):
        """Delete all preferences"""
        if self._user_preferences_exists(tsa_user):
            user_preferences = UserPreferences.objects.using('user').get(user_id=tsa_user.user_id)
            user_preferences.result_fields = ''
            user_preferences.show_not_downloadable = False
            user_preferences.save()


class BasketJson(Preferences):
    """
    Save and read the basket (logged-in users only)
    see https://code.naturkundemuseum.berlin/db-devel/tsa/-/wikis/Basket-and-user-preferences
    """
    @require_authentication
    def get(self, request):
        """
        Read the contents of the basket
        Returns 'error':
            * when not authenticated
            * when multiple baskets found
        """
        context, params = self._prepare_context(request)
        try:
            tsa_user = self._get_tsa_user(request)
            if self._user_preferences_exists(tsa_user):
                user_preferences = self._get_user_preferences(tsa_user)
                if user_preferences.basket:
                    return JsonResponse({'basket': json.loads(user_preferences.basket)})

            return JsonResponse({'basket': None})

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Error': 'server_error'})

    @require_authentication
    def post(self, request):
        """
        Save the contents of the basket
        Returns true when save basket succeeded.
        Returns 'error' when:
            * when not authenticated
            * when multiple baskets found
        """
        context, params = self._prepare_context(request)
        try:
            tsa_user = self._get_tsa_user(request)
            logging.info(params)
            if 'clear' in params and params['clear'] == 'true':
                self._clear_basket(tsa_user)
            elif 'contents' in params:
                self._save_basket(tsa_user, params)

            return JsonResponse({'Response': True})

        except Exception as error:
            logging.exception(error)
            return JsonResponse({'Response': False, 'Error': 'server_error'})

    def _clear_basket(self, tsa_user):
        """Delete basket
        """
        if self._user_preferences_exists(tsa_user):
            user_preferences = UserPreferences.objects.using('user').get(user_id=tsa_user.user_id)
            user_preferences.basket = ''
            user_preferences.save()

    def _save_basket(self, tsa_user, params):
        """
        Save contents in basket, create basket if it doen't exist
        """
        # create a basket for this user, if it didn't exist already
        if not self._user_preferences_exists(tsa_user):
            UserPreferences(
                user_id=tsa_user.user_id,
                basket=params['contents']
            ).save()

        # update existing basket
        else:
            user_preferences = UserPreferences.objects.using('user').get(user_id=tsa_user.user_id)
            user_preferences.basket = params['contents']
            user_preferences.save()

# -*- coding: utf-8 -*-
"""
Custom authentication for TSA

see: https://docs.djangoproject.com/en/4.1/topics/auth/customizing/
"""

from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.models import User
from django.contrib.auth import hashers
from api.user_models import Users, TSARole, AuthUser
import hashlib
import logging
import traceback


class TSAUser(User):
    """Proxy model for django.contrib.auth.models.User,
    with modified has_perm()
    see https://docs.djangoproject.com/en/4.1/topics/db/models/#proxy-models"""

    def has_perm(self, perm_name):
        """
        Check if logged-in user has a specific permission
        Read permissions from tsa_user_data.user_permissions

        perm_name: string permission name as in tsa_user_data.user_permissions
        returns: boolean
        """
        try:
            perms = self._get_perms()
            if perm_name in perms.keys() and perms[perm_name]:
                return True
            else:
                return False
        except Exception:
            logging.error(traceback.print_exc())
            return False

    def get_all_permissions(self):
        """
        Get all permissions of logged-in user.
        Read permissions from tsa_user_data.user_permissions
        To do: read group permissions?

        returns: set of strings
        """
        try:
            perms = self._get_perms()
            perms = set(
                    [key for key, val in perms.items()
                     if key not in ['id', 'user_id'] and val != 0]
                )
            return perms
        except Exception:
            logging.error(traceback.print_exc())
            return False

    def _get_perms(self):
        """
        Gets the id of the user in the tsa_user_data.users table,
        gets the perms as dict from tsa_user_data.tsa_role table

        Returns
        -------
        Dict of roles
        """
        tsa_user = Users.objects.using('user').get(user_name=self.username)
        perms = TSARole.objects.using('user').filter(id=tsa_user.user_role.id).values()[0]
        return perms


    class Meta:
        """Mark this model as a proxy (of django.contrib.auth.models.User)"""
        proxy = True
        app_label = 'tsa'

class TSASuperUser(User):
    """
    gets a Django superuser from the auth_user table
    """
    def get_all_permissions(self):
        perms = TSARole.objects.using('user').filter(role_name="admin").values()[0]
        return perms

    class Meta:
        """Mark this model as a proxy (of django.contrib.auth.models.User)"""
        proxy = True
        app_label = 'tsa_superuser'

class TSAGuestBackend(BaseBackend):
    """
    Authenticate the guest user with password guest.
    """

    def authenticate(self, request, username=None, password=None):
        login_valid = ('guest' == username)
        pwd_valid = ('guest' == password)
        if login_valid and pwd_valid:
            # get the corresponding Django User object, or create one
            try:
                user = TSAUser.objects.get(username=username)
            except User.DoesNotExist:
                user = TSAUser(username=username, password=password)
                user.save()
            return user

        # login failed
        return None

    def get_user(self, user_id):
        try:
            return TSAUser.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None


class TSAAuthBackend(BaseBackend):
    """
    Authenticate against the tsa_user_data DB.
    """

    def authenticate(self, request, username=None, password=None):
        try:
            # check username/password against tsa_user_data.users
            tsa_user = Users.objects.using('user').get(user_name=username)
            login_valid = (tsa_user.user_name == username)
            hex_password = hashlib.md5(password.encode('utf-8')).hexdigest()
            pwd_valid = (tsa_user.user_pass == hex_password)

        except Exception:
            # no user for provided credentials in tsa_user_data.users
            logging.error(traceback.print_exc())
            logging.error('User credentials could not be authenticated')
            return None

        if login_valid and pwd_valid:
            # get the corresponding Django User object, or create one
            try:
                user = TSAUser.objects.get(username=username)
            except User.DoesNotExist:
                user = TSAUser(username=username, password=password)
                user.save()
            return user

        # login failed
        return None

    def get_user(self, user_id):
        try:
            return TSAUser.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None

class TSASuperuserBackend(BaseBackend):
    """
    Authenticate the frontend against the Django admin superuser.
    """

    def authenticate(self, request, username=None, password=None):
        try:
            login_valid = ('tsa_admin' == username)
            tsa_user = AuthUser.objects.using('user').get(username=username)
            pwd_valid = hashers.check_password(password, tsa_user.password)
            if login_valid and pwd_valid:
                # get the corresponding Django User object, or create one
                try:
                    user = TSASuperUser.objects.get(username=username)
                except User.DoesNotExist:
                    user = TSASuperUser(username=username, password=password)
                    user.save()
                return user

            # login failed
            return None

        except Exception:
            return None

    def get_user(self, user_id):
        try:
            return TSASuperUser.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None

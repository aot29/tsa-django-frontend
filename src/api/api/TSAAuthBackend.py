# -*- coding: utf-8 -*-
"""
Custom authentication for TSA

see: https://docs.djangoproject.com/en/4.1/topics/auth/customizing/
"""

from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.models import User
from api.user_models import Users
import hashlib
import logging
import traceback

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
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                user = User(username=username, password=password)
                user.save()
            return user
        
        # login failed           
        return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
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
        except:
            # no user for provided credentials in tsa_user_data.users 
            logging.info(traceback.print_exc())
            logging.info('User credentials could not be authenticated')
            return None
            
        if login_valid and pwd_valid:
            # get the corresponding Django User object, or create one
            try:
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                user = User(username=username, password=password)
                user.save()
            return user

        # login failed           
        return None
            
    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
            
# -*- coding: utf-8 -*-
"""
Custom authentication for TSA

see: https://docs.djangoproject.com/en/4.1/topics/auth/customizing/
"""

from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.models import User, AnonymousUser 
import logging

class TSAGuestBackend(BaseBackend):
    """
    Authenticate the guest user with password guest.
    """
    def authenticate(self, request, username=None, password=None):
        login_valid = ('guest' == username)
        pwd_valid = ('guest' == password)
        if login_valid and pwd_valid:
            try:
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                user = User(username=username, password=password)
                user.save()
            return user
        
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
     return None
            
            
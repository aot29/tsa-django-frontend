# -*- coding: utf-8 -*-
from django.views import View
from django.core.exceptions import PermissionDenied
from django.conf import settings
from django.shortcuts import redirect

from datetime import datetime
from abc import ABC, abstractmethod
from functools import wraps

import logging
logging.basicConfig(level='INFO')

def require_authentication(func):
    """
    Decorates the get method of View objects, 
    Checks whether the user has been authnticated prior t serving the view.

    Example
    
    class MyView(View):
        @require_authentication
        get(self, request):
            return render(request, ...)
    """
    @wraps(func)
    def wrapper(self, request):
        """
        Decorates the get method of View objects, 
        which always haa this signature
        
        self: the Django View object's method "self" parameter
        request: a Django request object
        """
        try:
            # check permissions or redirect to login page                        
            if not request.user.is_authenticated:
                raise PermissionDenied()
            return func(self, request)
        except PermissionDenied as error:
            # no permission -> redirect to login page                        
            logging.exception(error)
            return redirect(settings.LOGOUT_REDIRECT_URL)
    return wrapper
    

class TSAView(View, ABC):
    """Abstract base class for TSA views."""

    @abstractmethod
    def get(self, request):
        raise NotImplementedError
        
    def _params_empty(self, params):
        """Checks if params list is empty or contains no values."""
        is_empty = True
        if not params or len(params) == 0:
            is_empty = True
        
        for key, val in params.items():
            # ignore these parameters when checking for empty parameter string
            if key in ['show', 'language', 'search_background']: continue
            elif key == 'from_year' and params['from_year'] == '1900': continue
            elif key == 'to_year' and params['to_year'] == str(datetime.now().year): continue
            
            if len(val) > 0:
                is_empty = False
                break
        return is_empty



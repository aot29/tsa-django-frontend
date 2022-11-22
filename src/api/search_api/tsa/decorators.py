# -*- coding: utf-8 -*-
from django.core.exceptions import PermissionDenied
from django.conf import settings
from django.shortcuts import redirect, render
from functools import wraps

import logging
logging.basicConfig(level='INFO')

def require_authentication(func):
    """
    Decorates the get method of View objects, 
    Checks whether the user has been authnticated prior to serving the view.
    Redirects to Login if fail.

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
        which always has this signature
        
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

def require_permission(perm_name):
    """
    Decorates the get method of View objects, 
    Check permission. If unauthorized, render error page.
    """
    def actual_decorator(func):        
        @wraps(func)
        def wrapper(self, request):
            """
            self:       the Django View object's method "self" parameter
            request:    a Django request object
            perm_name:  string name of a permission 
                        as in tsa_user_data.user_rights table, e.g. "search"
            """
            try:
                if not request.user.has_perm(perm_name):
                    raise PermissionDenied()
                return func(self, request)
    
            except PermissionDenied as error:
                # no permission -> redirect to login page                        
                logging.exception(error)
                return render(request, 'error/error.html', {'error': 'http_error_403'})
        return wrapper
    return actual_decorator
    
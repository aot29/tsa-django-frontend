# -*- coding: utf-8 -*-
from django.views import View
from datetime import datetime
from abc import ABC, abstractmethod

import logging
logging.basicConfig(level='INFO')


class TSAView(View, ABC):
    """Abstract base class for TSA views."""

    @abstractmethod
    def get(self, request):
        raise NotImplementedError
    
    def _get_permissions(self, request):
        #logging.info(TSAGuestBackend().get_user(1).is_authenticated)
        #logging.info([s for s in Session.objects.all()])
        #logging.info(request.session['user_id'])
        #logging.info(request.user.is_authenticated)
        return request.user.is_authenticated

    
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



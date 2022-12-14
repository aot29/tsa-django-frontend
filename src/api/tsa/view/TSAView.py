# -*- coding: utf-8 -*-
from django.views import View

from datetime import datetime
from abc import ABC, abstractmethod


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
            if key in ['show', 'language', 'search_background', 'order_by', 'sort', 'results_per_page', 'map_max']: continue
            elif key == 'from_year' and params['from_year'] == '1900': continue
            elif key == 'to_year' and params['to_year'] == str(datetime.now().year): continue
            
            if len(val) > 0:
                is_empty = False
                break
        return is_empty

    def _prepare_context(self, request):
        """ get a set of permission names, used in template for menus etc."""
        context = {}
        context['username'] = request.user.username
        context['permissions'] = request.user.get_all_permissions()
        context['authenticated'] = request.user.is_authenticated
        return context


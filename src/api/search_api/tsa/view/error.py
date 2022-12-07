# -*- coding: utf-8 -*-
from django.shortcuts import render
from search_api.tsa.view.TSAView import TSAView

import logging
logging.basicConfig(level='INFO')

class Error403View(TSAView):
    def get(self, request):
        """Display custom error 403 forbidden page"""
        context = self._prepare_context(request)
        context['error'] = 'http_error_403'
        return render(request, 'error/error.html', context)



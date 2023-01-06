# -*- coding: utf-8 -*-
from django.shortcuts import render
from tsa.view.TSAView import TSAView

import logging
logging.basicConfig(level='INFO')

class DocView(TSAView):

    def get(self, request):
      return render(request, "docs/api.html", None)
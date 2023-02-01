# -*- coding: utf-8 -*-
import logging
from django.shortcuts import render
from tsa.view.TSAView import TSAView
from tsa.view.decorators import require_authentication, require_permission


class BasketView(TSAView):

    @require_authentication
    @require_permission('search')
    def get(self, request):
        """
        List the recordings in the basket.
        The contents of the basket is stored in LocalStorage in the browser.
        The basket contains a list of unique_identifiers of recordings.

        Note that: basket contents is kept in the browser, because if the contents
        where stored in the databse, it would not be possible to tell apart
        the baskets of multiple guest users.

        Example:
            http://localhost:8000/search/basket.html?basket=FRA:Accipiter_gentilis_PF00001

        """
        context = self._prepare_context(request)
        try:

            ############## HIER

            # return results HTML
            return render(request, 'results/basket.html', context)

        except Exception as error:
            logging.exception(error)
            context['error'] = 'server_error'
            return render(request, 'search/search.html', context)

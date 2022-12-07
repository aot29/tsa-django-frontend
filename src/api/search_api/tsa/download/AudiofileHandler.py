# -*- coding: utf-8 -*-
class AudioFileHandler:
    def __init__(self, request):
        # query parameters
        self.params = dict(request.GET.items())

    def run(self):
        """Fetch results from database."""


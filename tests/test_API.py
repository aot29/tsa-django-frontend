# -*- coding: utf-8 -*-
import requests
import unittest
from os import path


class test_API(unittest.TestCase):
    API_URL = "http://localhost:8000"

    def setUp(self):
        self.client = requests.session()
        super().setUp()

    def _login(self, username, password):
        URL = path.join(test_API.API_URL, 'login/')
        # Retrieve the CSRF token first
        self.client.get(URL)  # sets cookie
        csrftoken = self.client.cookies['csrftoken']

        # Pass CSRF token both in login parameters (csrfmiddlewaretoken)
        # and in the session cookies (csrf in client.cookies)
        login_data = dict(
                        username='guest', password='guest',
                        csrfmiddlewaretoken=csrftoken, next='/')
        # use client.post, not requests.post
        self.client.post(URL, data=login_data, headers=dict(Referer=URL))

        # return csrftoken after login
        return self.client.cookies['csrftoken']

    def tearDown(self):
        self.client.close()

# -*- coding: utf-8 -*-
import requests
import unittest
from os import path
import json


class test_API(unittest.TestCase):
    API_URL = "http://localhost:8000"
    fields = ['species', 'subspecies', 'locality', 'administrative_area',
              'country', 'state', 'scenic_area', 'latitude', 'longitude',
              'altitude', 'recording_date', 'recording_time', 'habitat',
              'sex', 'age', 'specimen', 'visual_identification', 'description',
              'description_en', 'sound_type', 'background_species',
              'sound_quality', 'recording_type', 'author', 'weather',
              'recording_equipment', 'tape_speed', 'tape_identifier',
              'tape_number', 'recording_number', 'track',
              'start_position', 'end_position', 'duration',
              'filename', 'filepath', 'alternate_filename', 'sample_rate']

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

        # return logged-in client
        return self.client

    def _get_attributes(self):
        """Get the full list of attributes for recordings
        Returns: Python list
        """
        resp = self.client.get(path.join(
                test_API.API_URL, "search/field_list.json"))
        json_obj = json.loads(resp.text)
        return list(json_obj)

    def tearDown(self):
        self.client.close()

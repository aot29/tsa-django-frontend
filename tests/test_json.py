# -*- coding: utf-8 -*-
from os import path
import requests
# import logging
from tests.test_API import test_API
import json


class test_json(test_API):

    def setUp(self):
        super().setUp()

    def test01(self):
        """Make sure the API is secured"""
        paths = ["query.json"]
        for json_path in paths:
            resp = requests.get(path.join(test_API.API_URL, "search", json_path))
            self.assertEqual(
                resp.status_code, 200,
                "Request failed with status code %d" % resp.status_code)
            self.assertTrue(
                'login' in resp.url,
                "Unexpected API response %s" % resp.text)

    def test02(self):
        """Empty query parameters returns a warning"""
        client = self._login('guest', 'guest')
        resp = client.get(path.join(test_API.API_URL, "search", "query.json"))
        self.assertTrue(
            'Warning' in resp.text,
            "Unexpected API response %s" % resp.text)

    def test03(self):
        """Search for 'Accipiter nisus' returns a list of recordings"""
        client = self._login('guest', 'guest')
        resp = client.get(path.join(
                test_API.API_URL,
                "search/query.json?species=Accipiter nisus (Eurasian sparrowhawk)"))
        json_obj = json.loads(resp.text)

        self.assertTrue(
            len(json_obj) > 0,
            "Unexpected API response %s" % resp.text)

        # check that all default columns are shown
        counter = 0
        for field in self.fields:
            if field in json_obj[0].keys():
                counter += 1
        self.assertEqual(
            len(self.fields), counter,
            "Unexpected API response %s" % resp.text)

    def test_04(self):
        """Test that the full list of attribute names
        can be obtained (as JSON)"""
        client = self._login('guest', 'guest')
        resp = client.get(path.join(
                test_API.API_URL, "search/field_list.json"))
        json_obj = json.loads(resp.text)
        self.assertTrue(
            len(json_obj) > 0,
            "Unexpected API response %s" % resp.text)

    def tearDown(self):
        super().tearDown()

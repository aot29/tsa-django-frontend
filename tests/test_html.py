# -*- coding: utf-8 -*-
from tests.test_API import test_API
import requests
from os import path
# import logging
from bs4 import BeautifulSoup


class test_download(test_API):
    # which fields to return if none specified in the GET request
    default_fields = ['species', 'duration', 'recording_date', 'locality',
                      'sound_type', 'description', 'usage_permission']

    def setUp(self):
        super().setUp()

    def test01(self):
        """Make sure the API is secured"""
        paths = ["query.html", "map.html"]
        for json_path in paths:
            resp = requests.get(path.join(test_API.API_URL, "search", json_path))
            self.assertEqual(
                resp.status_code, 200,
                "Request failed with status code %d" % resp.status_code)
            self.assertTrue(
                'login' in resp.url,
                "Unexpected API response %s" % resp.text)

    def test02(self):
        """Empty query parameters returns the input form"""
        client = self._login('guest', 'guest')
        resp = client.get(path.join(test_API.API_URL, "search", "query.html"))
        soup = BeautifulSoup(resp.content, "html.parser")
        form = soup.find(id="search_form")
        self.assertTrue(
            form,
            "Unexpected API response %s" % resp.text)

    def test03(self):
        """Search for 'Accipiter nisus' returns a list of recordings"""
        client = self._login('guest', 'guest')
        resp = client.get(path.join(
                test_API.API_URL,
                "search/query.html?species=Accipiter nisus (Eurasian sparrowhawk)"))
        soup = BeautifulSoup(resp.content, "html.parser")

        # check results table
        table = soup.find(id="results_table")
        self.assertTrue(table, "Unexpected API response %s" % resp.text)

        # check that default columns are shown
        for field in self.default_fields:
            th = soup.find(id="th_" + field)
        self.assertTrue(th, "Unexpected API response %s" % resp.text)

    def test04(self):
        """Test that the map for 'Accipiter nisus' is shown"""
        client = self._login('guest', 'guest')
        resp = client.get(path.join(
                test_API.API_URL,
                "search/map.html?species=Accipiter nisus (Eurasian sparrowhawk)"))
        soup = BeautifulSoup(resp.content, "html.parser")

        # check the map element is present
        map_el = soup.find(id="map")
        self.assertTrue(map_el, "Unexpected API response %s" % resp.text)

    def tearDown(self):
        super().tearDown()

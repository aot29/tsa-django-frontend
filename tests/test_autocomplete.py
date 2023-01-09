# -*- coding: utf-8 -*-
import requests
from os import path
# import logging
from tests.test_API import test_API


class test_autocomplete(test_API):
    API_URL = "http://localhost:8000"

    def setUp(self):
        super().setUp()

    def test01(self):
        """Make sure the API is secured"""
        paths = ['species.json', 'countries.json', 'states.json']
        for json_path in paths:
            resp = requests.get(path.join(test_API.API_URL, "autocomplete", json_path))
            self.assertEqual(
                resp.status_code, 200,
                "Request failed with status code %d" % resp.status_code)
            self.assertTrue(
                'login' in resp.url,
                "Unexpected API response %s" % resp.text)

    def test02(self):
        """Test the species autocomplete by
        listing species of genus `Accipiter`
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/species.json?q=accipiter&field=species&language=english")
        resp = self.client.get(url)
        self.assertTrue(
            "Accipiter gentilis (Northern goshawk)" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test03(self):
        """Test the species autocomplete by
        listing species with English name `Goshawk`
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/species.json?q=Goshawk&field=common_name&language=english")
        resp = self.client.get(url)
        self.assertTrue(
            "Northern goshawk (Accipiter gentilis)" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test04(self):
        """Test the species autocomplete by
        listing species with German name `Habicht`
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/species.json?q=Habicht&field=common_name&language=deutsch")
        resp = self.client.get(url)
        self.assertTrue(
            "Habicht (Accipiter gentilis)" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test05(self):
        """Test the countries autocomplete by
        listing countries with English name starting with "ger"
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/countries.json?q=ger&language=english")
        resp = self.client.get(url)
        self.assertTrue(
            "Germany" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test06(self):
        """Test the countries autocomplete by
        listing countries with German name starting with "deu"
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/countries.json?q=deu&language=deutsch")
        resp = self.client.get(url)
        self.assertTrue(
            "Deutschland" in resp.text,
            "Unexpected API response %s" % resp.text)

    def tearDown(self):
        super().tearDown()

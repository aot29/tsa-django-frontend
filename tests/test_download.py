# -*- coding: utf-8 -*-
from tests.test_API import test_API
import requests
from os import path
# import logging
import json


class test_download(test_API):

    def setUp(self):
        super().setUp()

    def test01(self):
        """Make sure the API is secured"""
        paths = ["query.csv", "query.json", "geo.json", "geo.kml"]
        for json_path in paths:
            resp = requests.get(path.join(test_API.API_URL, "search", json_path))
            self.assertEqual(
                resp.status_code, 200,
                "Request failed with status code %d" % resp.status_code)
            self.assertTrue(
                'login' in resp.url,
                "Unexpected API response %s" % resp.text)

    def test02(self):
        """Test the CSV download by
        getting all entries for `Accipiter nisus`
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "search/query.csv?species=accipiter nisus (Eurasian sparrowhawk)&language=english")
        resp = self.client.get(url)

        # check the column count of the csv
        field_counter = 0
        for field in self.fields:
            if field not in str(resp.content):
                break
            field_counter += 1
        self.assertEqual(
            len(self.fields), field_counter,
            "Unexpected API response %s" % resp.text)

        # check that the species name is present
        self.assertTrue(
            'Accipiter nisus' in str(resp.content),
            "Unexpected API response %s" % resp.text)

    def test03(self):
        """Test the JSON download by
        getting all entries for `Accipiter nisus`
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "search/query.json?species=accipiter nisus (Eurasian sparrowhawk)\
                    &language=english")
        resp = self.client.get(url)
        json_obj = json.loads(resp.text)

        # check the key count of the first entry
        field_counter = 0
        for field in self.fields:
            if field not in json_obj[0].keys():
                break
            field_counter += 1
        self.assertEqual(
            len(self.fields), field_counter,
            "Unexpected API response %s" % resp.text)

        # check that the species name is present in the first entry
        self.assertTrue(
            'Accipiter nisus' in json_obj[0]['species'],
            "Unexpected API response %s" % resp.text)

    def test04(self):
        """Test the GeoJSON download by
        getting all entries for `Accipiter nisus`
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "search/geo.json?species=accipiter nisus (Eurasian sparrowhawk)\
                    &language=english")
        resp = self.client.get(url)
        json_obj = json.loads(resp.text)

        # check that the JSON response is of the correct rtype
        self.assertEqual(json_obj['type'], 'FeatureCollection',
                         "Unexpected API response %s" % resp.text)

        # check that the call returns several "features" (as they are called in GeoJson)
        self.assertTrue(len(json_obj['features']) > 0,
                        "Unexpected API response %s" % resp.text)

    def test05(self):
        """Test the Geo KML download by
        getting all entries for `Accipiter nisus`
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "search/geo.kml?species=accipiter nisus (Eurasian sparrowhawk)\
                    &language=english")
        resp = self.client.get(url)

        # check that the KML response is of the correct rtype
        self.assertTrue(
            'xmlns="http://www.opengis.net/kml/2.2"' in str(resp.content),
            "Unexpected API response %s" % resp.text)
        # check that the call returns several "Points" (as they are called in GeoJson)
        self.assertTrue(str(resp.content).count('Point') > 0,
                        "Unexpected API response %s" % resp.text)

    def tearDown(self):
        super().tearDown()

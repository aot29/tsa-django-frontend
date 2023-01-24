# -*- coding: utf-8 -*-
import requests
from os import path
# import logging
from tests.test_API import test_API


class test_autocomplete(test_API):

    def setUp(self):
        super().setUp()

    def test01(self):
        """Make sure the API is secured"""
        paths = [
            'species.json', 'countries.json', 'states.json',
            'areas.json', 'scenes.json', 'localities.json',
            'recordist.json', 'equipment.json', 'collection.json',
            'uid.json', 'habitats.json', 'sound_types.json', 'tapes.json'
        ]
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
        listing countries with English name containing with "ger"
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
        listing countries with German name containing "land"
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/countries.json?q=land&language=deutsch")
        resp = self.client.get(url)
        self.assertTrue(
            "Deutschland" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test07(self):
        """Test the states autocomplete by
        listing states with name containing "canar"
        (state names are not translated)
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/states.json?q=canar")
        resp = self.client.get(url)
        self.assertTrue(
            "Canary Islands" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test08(self):
        """Test the areas autocomplete by
        listing administrative areas with name containing "ber"
        (administrative area names are not translated)
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/areas.json?q=ber")
        resp = self.client.get(url)
        self.assertTrue(
            "Berlin" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test09(self):
        """Test the scenes autocomplete by
        listing scenic areas with name containing "pyr"
        (scenic area names are not translated)
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/scenes.json?q=pyr")
        resp = self.client.get(url)
        self.assertTrue(
            "Pyrenees" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test10(self):
        """Test the localities autocomplete by
        listing localities with name containing "isla"
        (locality names are not translated)
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/localities.json?q=isla")
        resp = self.client.get(url)
        self.assertTrue(
            "Island" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test11(self):
        """Test the recordists autocomplete by
        listing recordists with name containing "brock"
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/recordist.json?q=brock")
        resp = self.client.get(url)
        self.assertTrue(
            "Tembrock" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test12(self):
        """Test the recording equipment autocomplete by
        listing recording equipment with name containing "nag"
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/equipment.json?q=nag")
        resp = self.client.get(url)
        self.assertTrue(
            "Nagra" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test13(self):
        """Test the collection autocomplete by
        listing collections with name containing "orn"
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/collection.json?q=orn")
        resp = self.client.get(url)
        self.assertTrue(
            "J_Orn" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test14(self):
        """Test the UID autocomplete by
        listing UIDs with name containing "FRA:"
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/uid.json?q=FRA:")
        resp = self.client.get(url)
        self.assertTrue(
            "FRA:Accipiter_gentilis_PF00001" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test15(self):
        """Test the habitats autocomplete by
        listing habitats with name containing "woo"
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/habitats.json?q=woo")
        resp = self.client.get(url)
        self.assertTrue(
            "Mixed woodland" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test16(self):
        """Test the sound_types autocomplete by
        listing sound_types with name containing "call"
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/sound_types.json?q=call")
        resp = self.client.get(url)
        self.assertTrue(
            "alarm call" in resp.text,
            "Unexpected API response %s" % resp.text)

    def test17(self):
        """Test the tapes autocomplete by
        listing tapes with name containing "Fa_"
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "autocomplete/tapes.json?q=Fa_")
        resp = self.client.get(url)
        self.assertTrue(
            "Fa_B4" in resp.text,
            "Unexpected API response %s" % resp.text)

    def tearDown(self):
        super().tearDown()

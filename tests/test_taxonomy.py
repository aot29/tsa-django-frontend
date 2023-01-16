# -*- coding: utf-8 -*-
import requests
from os import path
# import logging
from tests.test_API import test_API
import json


class test_taxonomy(test_API):

    def setUp(self):
        super().setUp()

    def test01(self):
        """Make sure the API is secured"""
        paths = [
            'taxon.json'
        ]
        for json_path in paths:
            resp = requests.get(path.join(test_API.API_URL, "search", json_path))
            self.assertEqual(
                resp.status_code, 200,
                "Request failed with status code %d" % resp.status_code)
            self.assertTrue(
                'login' in resp.url,
                "Unexpected API response %s" % resp.text)

    def test02(self):
        """
        Get the taxonomy tree for class 'Aves'
        The expected result is:
        * all the children of class Aves
        * all the other classes in the tree, without children
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "search/taxon.json?class=Aves")
        resp = self.client.get(url)
        json_obj = json.loads(resp.text)

        # check that the classes in the tree have been returned
        self.assertTrue(
            len(json_obj) > 0,
            "Unexpected API response %s" % resp.text)

        # check that the class Aves has children
        self.assertTrue(
            len(json_obj['Aves']['children']) > 0,
            "Unexpected API response %s" % resp.text)

        # check that the class Aves has a count
        self.assertTrue(
            json_obj['Aves']['count'] > 0,
            "Unexpected API response %s" % resp.text)

    def test03(self):
        """
        Get the taxonomy tree for ordo 'Accipitriformes'
        The expected result is:
        * all the children of ordo Accipitriformes
        * all the classes in the tree, without children
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "search/taxon.json?class=Aves&ordo=Accipitriformes")
        resp = self.client.get(url)
        json_obj = json.loads(resp.text)

        # check that the classes in the tree have been returned
        self.assertTrue(
            len(json_obj) > 0,
            "Unexpected API response %s" % resp.text)

        # check that the ordo Accipitriformes has children
        self.assertTrue(
            len(json_obj['Aves']['children']['Accipitriformes']['children']) > 0,
            "Unexpected API response %s" % resp.text)

        # check that the ordo Accipitriformes has a count
        self.assertTrue(
            json_obj['Aves']['children']['Accipitriformes']['count'] > 0,
            "Unexpected API response %s" % resp.text)

    def test04(self):
        """
        Get the taxonomy tree for family 'Accipitridae'
        The expected result is:
        * all the children of family 'Accipitridae'
        * all the classes in the tree, without children
        * all the ordo in class Aves, without children
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "search/taxon.json?class=Aves&ordo=Accipitriformes&familia=Accipitridae")
        resp = self.client.get(url)
        json_obj = json.loads(resp.text)

        # check that the classes in the tree have been returned
        self.assertTrue(
            len(json_obj) > 0,
            "Unexpected API response %s" % resp.text)

        # check that the ordo in class Aves have been returned
        self.assertTrue(
            len(json_obj['Aves']) > 0,
            "Unexpected API response %s" % resp.text)

        # check that the family Accipitridae has children
        self.assertTrue(
            len(
                json_obj['Aves']['children']
                ['Accipitriformes']['children']['Accipitridae']['children']
            ) > 0,
            "Unexpected API response %s" % resp.text)

        # check that the family Accipitridae has a count
        self.assertTrue(
            json_obj['Aves']['children']
            ['Accipitriformes']['children']['Accipitridae']['count'] > 0,
            "Unexpected API response %s" % resp.text)

    def test05(self):
        """
        Get the taxonomy tree for genus 'Accipiter'
        The expected result is:
        * all the species in genus Accipiter
        * all the classes in the tree, without children
        * all the ordo in class Aves, without children
        * all the genus of family 'Accipitridae', without children
        """
        self._login('guest', 'guest')
        url = path.join(
                test_API.API_URL,
                "search/taxon.json?class=Aves&ordo=Accipitriformes&familia=Accipitridae&genus=Accipiter")
        resp = self.client.get(url)
        json_obj = json.loads(resp.text)

        # check that the classes in the tree have been returned
        self.assertTrue(
            len(json_obj) > 0,
            "Unexpected API response %s" % resp.text)

        # check that the ordo in class Aves have been returned
        self.assertTrue(
            len(json_obj['Aves']) > 0,
            "Unexpected API response %s" % resp.text)

        # check that the families in ordo Accipitriformes have been returned
        self.assertTrue(
            len(json_obj['Aves']['children']['Accipitriformes']['children']) > 0,
            "Unexpected API response %s" % resp.text)

        # check that the genus Accipiter has children
        self.assertTrue(
            len(
                json_obj['Aves']['children']
                ['Accipitriformes']['children']
                ['Accipitridae']['children']['Accipiter']['children']) > 0,
            "Unexpected API response %s" % resp.text)

        # check that the genus Accipiter has a count
        self.assertTrue(
            json_obj['Aves']['children']
            ['Accipitriformes']['children']
            ['Accipitridae']['children']['Accipiter']['count'] > 0,
            "Unexpected API response %s" % resp.text)

    def tearDown(self):
        super().tearDown()

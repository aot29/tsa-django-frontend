# -*- coding: utf-8 -*-
from os import path
# import logging
from tests.test_API import test_API
import json


class test_json(test_API):
    def test_01(self):
        """Test that the full list of attribute names
        can be obtained (as JSON)"""
        client = self._login('guest', 'guest')
        resp = client.get(path.join(
                test_API.API_URL, "search/field_list.json"))
        json_obj = json.loads(resp.text)
        self.assertTrue(
            len(json_obj) > 0,
            "Unexpected API response %s" % resp.text)

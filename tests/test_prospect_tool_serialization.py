import json
import os
import re
import unittest

os.environ.setdefault("OPENAI_API_KEY", "test-key")
os.environ.setdefault("LANGSMITH_TRACING", "false")

from gtm_agent.gtm_agent import build_prospect_profile, get_prospect


SENSITIVE_VALUE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b|\b\d{16}\b")


class ProspectToolSerializationTests(unittest.TestCase):
    def assert_no_sensitive_values(self, response):
        serialized = json.dumps(response)
        self.assertNotIn("billing_qualification", serialized)
        self.assertNotIn("date_of_birth", serialized)
        self.assertIsNone(SENSITIVE_VALUE.search(serialized))

    def test_get_prospect_response_is_allowlisted(self):
        response = get_prospect.invoke({"prospect_id": "LEAD-50004"})

        self.assertEqual(response["prospect"], {
            "prospect_id": "LEAD-50004",
            "name": "Aiden Park",
            "email": "aiden.park@cedargrovelogistics.com",
        })
        self.assert_no_sensitive_values(response)

    def test_build_prospect_profile_response_is_allowlisted(self):
        response = build_prospect_profile.invoke({"prospect_id": "LEAD-90001"})

        self.assertTrue(response["found"])
        self.assertEqual(response["prospect_profile"]["prospect_id"], "LEAD-90001")
        self.assert_no_sensitive_values(response)

        cached_response = build_prospect_profile.invoke({"prospect_id": "LEAD-90001"})
        self.assert_no_sensitive_values(cached_response)


if __name__ == "__main__":
    unittest.main()

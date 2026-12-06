"""Client rejection of frozen publication is distinct from IOC model quality."""
from datetime import datetime, timezone
import unittest
from epics_lab.client import Client


class PublicationFreshnessTests(unittest.TestCase):
    def sample(self, quality="GOOD", age=0):
        return {"24": {"QUALITY": quality, "TIMESTAMP": datetime.fromtimestamp(1000 - age, timezone.utc).isoformat(), "STALE:AFTER": 1, "AGE": 0.01}}

    def test_frozen_good_sample_is_not_a_fresh_snapshot(self):
        with self.assertRaisesRegex(TimeoutError, "publication may have stalled"):
            Client.validate_freshness(self.sample(age=8), now=1000)

    def test_fresh_good_values_are_preserved_exactly(self):
        sample = self.sample(age=.2)
        self.assertIs(Client.validate_freshness(sample, now=1000), sample)
        self.assertEqual(sample["24"]["AGE"], .01)

    def test_expected_stale_or_invalid_sample_is_retained(self):
        for quality in ("STALE", "INVALID", "DISCONNECTED"):
            sample = self.sample(quality, age=8)
            self.assertIs(Client.validate_freshness(sample, now=1000), sample)

    def test_good_without_a_valid_timestamp_is_rejected(self):
        for stamp in ("", "bad"):
            sample = self.sample(); sample["24"]["TIMESTAMP"] = stamp
            with self.assertRaises(TimeoutError):
                Client.validate_freshness(sample, now=1000)

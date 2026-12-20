"""Security-related settings regression tests.

These tests use the standard library so they can run even when the legacy
Django 1.9 application cannot start on a newer Python runtime.
"""

import importlib
import os
import unittest
from unittest import mock


class SecuritySettingsTests(unittest.TestCase):
    def load_settings(self, **environment):
        names = ("DJANGO_SECRET_KEY", "DJANGO_DEBUG", "DJANGO_ALLOWED_HOSTS")
        with mock.patch.dict(os.environ, environment):
            for name in names:
                if name not in environment:
                    os.environ.pop(name, None)
            import mysite.settings
            return importlib.reload(mysite.settings)

    def tearDown(self):
        import mysite.settings
        importlib.reload(mysite.settings)

    def test_secret_key_comes_from_environment_when_configured(self):
        settings = self.load_settings(DJANGO_SECRET_KEY="test-secret-from-env")
        self.assertEqual(settings.SECRET_KEY, "test-secret-from-env")

    def test_missing_secret_key_uses_a_generated_value(self):
        settings = self.load_settings()
        self.assertTrue(settings.SECRET_KEY)
        self.assertNotIn("274@avqmrhjc95928pdrd2", settings.SECRET_KEY)

    def test_debug_is_disabled_by_default(self):
        settings = self.load_settings()
        self.assertFalse(settings.DEBUG)

    def test_debug_requires_explicit_opt_in(self):
        settings = self.load_settings(DJANGO_DEBUG="true")
        self.assertTrue(settings.DEBUG)

    def test_allowed_hosts_are_parsed_from_environment(self):
        settings = self.load_settings(DJANGO_ALLOWED_HOSTS="example.com, www.example.com")
        self.assertEqual(settings.ALLOWED_HOSTS, ["example.com", "www.example.com"])


if __name__ == "__main__":
    unittest.main()

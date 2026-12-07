# Copyright 2026 Daniel Cejudo Echeverry (RemontiaLabs)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from unittest.mock import patch

import requests

from odoo.tests import TransactionCase, tagged

from ..models.website import USER_VALUES_URL

FAKE_FONT_CSS = b"""@font-face {
  font-family: 'Fake';
  src: url(https://fonts.gstatic.com/s/fake/v1/fake.woff2) format('woff2');
}
"""


class FakeResponse:
    def __init__(self, content: bytes) -> None:
        self.content = content


def fake_google_get(session, url, **kwargs) -> FakeResponse:
    """Stand-in for requests.Session.get: no request ever leaves the test."""
    if url.startswith("https://fonts.googleapis.com/"):
        return FakeResponse(FAKE_FONT_CSS)
    return FakeResponse(b"fake-woff2-binary")


@tagged("post_install", "-at_install")
class TestLocalizeGoogleFonts(TransactionCase):
    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        cls.website = cls.env.ref("website.default_website")

    def _patch_google(self, **kwargs):
        return patch.object(requests.Session, "get", autospec=True, **kwargs)

    def test_localize_default_fonts(self) -> None:
        with self._patch_google(side_effect=fake_google_get) as mock_get:
            localized = self.website._localize_remote_google_fonts()
        self.assertEqual(localized, ["Inter", "Inter Tight"])
        self.assertEqual(self.website._get_remote_google_fonts(), [])
        self.assertEqual(
            sorted(self.website._get_local_google_fonts()), ["Inter", "Inter Tight"]
        )
        # Only Google Fonts hosts were contacted, and only through the mock.
        for call in mock_get.call_args_list:
            self.assertRegex(
                call.args[1], r"^https://fonts\.(googleapis|gstatic)\.com/"
            )

    def test_keep_existing_local_fonts(self) -> None:
        montserrat = self.env["ir.attachment"].create(
            {
                "name": "Montserrat (google-font)",
                "raw": b"/* local font */",
                "mimetype": "text/css",
                "public": True,
            }
        )
        self.website._get_scss_assets().make_scss_customization(
            USER_VALUES_URL, {"google-local-fonts": f"('Montserrat': {montserrat.id})"}
        )
        with self._patch_google(side_effect=fake_google_get):
            self.website._localize_remote_google_fonts()
        fonts = self.website._get_local_google_fonts()
        self.assertEqual(fonts["Montserrat"], montserrat.id)
        self.assertIn("Inter", fonts)

    def test_network_error_keeps_remote_fonts(self) -> None:
        logger = "odoo.addons.website_google_fonts_privacy.models.website"
        with (
            self._patch_google(side_effect=requests.ConnectionError("offline")),
            self.assertLogs(logger, level="WARNING"),
        ):
            localized = self.website._localize_remote_google_fonts()
        self.assertEqual(localized, [])
        self.assertEqual(
            self.website._get_remote_google_fonts(), ["Inter", "Inter Tight"]
        )

    def test_install_schedules_localization(self) -> None:
        cron = self.env.ref(
            "website_google_fonts_privacy.ir_cron_localize_google_fonts"
        )
        triggers = self.env["ir.cron.trigger"].search([("cron_id", "=", cron.id)])
        self.assertTrue(triggers, "post_init_hook must trigger the cron")

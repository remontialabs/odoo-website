# Copyright 2026 Daniel Cejudo Echeverry (RemontiaLabs)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo.tests import HttpCase, tagged

PRECONNECT = '<link rel="preconnect" href="https://fonts.gstatic.com/"'


@tagged("post_install", "-at_install")
class TestGoogleFontsPreconnect(HttpCase):
    def _get_homepage(self) -> str:
        """Fetch the homepage as an anonymous visitor and return its HTML."""
        response = self.url_open("/")
        self.assertEqual(response.status_code, 200)
        # Sanity check: the <head> was rendered, so an absence is meaningful.
        self.assertIn('rel="canonical"', response.text)
        return response.text

    def test_preconnect_removed(self) -> None:
        self.assertNotIn(PRECONNECT, self._get_homepage())

    def test_preconnect_present_without_module_view(self) -> None:
        """Control test: proves that our view is what removes the hint.

        If this test fails, Odoo no longer adds the preconnect and this part
        of the module can be dropped.
        """
        self.env.ref("website_google_fonts_privacy.layout").active = False
        self.assertIn(PRECONNECT, self._get_homepage())

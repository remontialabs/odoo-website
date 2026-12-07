# Copyright 2026 Daniel Cejudo Echeverry (RemontiaLabs)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo.tests import TransactionCase, tagged

CSS_WITH_REMOTE_FONTS = """
@import url("https://fonts.googleapis.com/css?family=Inter:300,300i,400,400i,700,700i&display=swap");
@import url("https://fonts.googleapis.com/css?family=Inter+Tight:300,500&display=swap");
@import url("https://fonts.googleapis.com/css?family=Inter:300&display=swap");
@import url("/web/content/412/google-font-Montserrat");
body{font-family:Inter}
"""


@tagged("post_install", "-at_install")
class TestRemoteGoogleFontsDetection(TransactionCase):
    def test_extract_remote_fonts(self) -> None:
        fonts = self.env["website"]._extract_remote_google_fonts(CSS_WITH_REMOTE_FONTS)
        # Duplicates removed, "+" decoded, local font ignored.
        self.assertEqual(fonts, ["Inter", "Inter Tight"])

    def test_extract_without_remote_fonts(self) -> None:
        css = '@import url("/web/content/412/google-font-Montserrat");body{color:red}'
        self.assertEqual(self.env["website"]._extract_remote_google_fonts(css), [])

    def test_default_website_loads_remote_fonts(self) -> None:
        """Odoo 18 default fonts (Inter, Inter Tight) are served by Google."""
        website = self.env.ref("website.default_website")
        self.assertEqual(website._get_remote_google_fonts(), ["Inter", "Inter Tight"])

    def test_detection_does_not_write_assets(self) -> None:
        """Detection must be read-only to avoid races with bundle generation."""
        attachments = self.env["ir.attachment"]
        domain = [("url", "=like", "/web/assets/%")]
        before = attachments.search_count(domain)
        self.env.ref("website.default_website")._get_remote_google_fonts()
        self.assertEqual(attachments.search_count(domain), before)

# Copyright 2026 Daniel Cejudo Echeverry (RemontiaLabs)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo import api, models


class WebEditorAssets(models.AbstractModel):
    _inherit = "web_editor.assets"

    @api.model
    def make_scss_customization(self, url, values):
        res = super().make_scss_customization(url, values)
        if not self.env.context.get(
            "website_google_fonts_privacy_skip_trigger"
        ) and self._is_font_customization(values):
            self.env["website"]._trigger_google_fonts_localization()
        return res

    @api.model
    def _is_font_customization(self, values: dict) -> bool:
        """Whether the saved SCSS values can change the fonts in use."""
        return any(key == "font" or key.endswith(("-font", "-fonts")) for key in values)

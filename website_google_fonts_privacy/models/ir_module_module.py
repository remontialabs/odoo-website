# Copyright 2026 Daniel Cejudo Echeverry (RemontiaLabs)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo import models


class IrModuleModule(models.Model):
    _inherit = "ir.module.module"

    def _theme_load(self, website):
        res = super()._theme_load(website)
        # A theme brings its own default fonts, often served by Google.
        self.env["website"]._trigger_google_fonts_localization()
        return res

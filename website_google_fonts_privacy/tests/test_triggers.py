# Copyright 2026 Daniel Cejudo Echeverry (RemontiaLabs)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from unittest.mock import patch

import requests

from odoo.api import call_kw
from odoo.tests import TransactionCase, tagged

from odoo.addons.website.models.ir_module_module import (
    IrModuleModule as WebsiteIrModuleModule,
)

from ..models.website import USER_VALUES_URL
from .test_localize import fake_google_get


@tagged("post_install", "-at_install")
class TestLocalizationTriggers(TransactionCase):
    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        cls.website = cls.env.ref("website.default_website")
        cls.cron = cls.env.ref(
            "website_google_fonts_privacy.ir_cron_localize_google_fonts"
        )
        # The editor's entry point: no skip flag in the context.
        cls.editor_assets = cls.env["web_editor.assets"].with_context(
            website_id=cls.website.id
        )

    def _count_triggers(self) -> int:
        return self.env["ir.cron.trigger"].search_count(
            [("cron_id", "=", self.cron.id)]
        )

    def test_font_change_triggers_localization(self) -> None:
        before = self._count_triggers()
        # Same entry point as the website editor (RPC): catches a lost @api.model.
        call_kw(
            self.editor_assets,
            "make_scss_customization",
            [USER_VALUES_URL, {"font": "'Roboto'"}],
            {},
        )
        self.assertEqual(self._count_triggers(), before + 1)

    def test_other_change_does_not_trigger(self) -> None:
        before = self._count_triggers()
        self.editor_assets.make_scss_customization(
            USER_VALUES_URL, {"header-template": "'hamburger'"}
        )
        self.assertEqual(self._count_triggers(), before)

    def test_localization_does_not_retrigger_itself(self) -> None:
        before = self._count_triggers()
        with patch.object(
            requests.Session, "get", autospec=True, side_effect=fake_google_get
        ):
            self.website._localize_remote_google_fonts()
        self.assertEqual(self._count_triggers(), before)

    def test_theme_load_triggers_localization(self) -> None:
        before = self._count_triggers()
        # No theme module is available in CI: replace the parent implementation.
        with patch.object(
            WebsiteIrModuleModule, "_theme_load", autospec=True
        ) as parent:
            self.env["ir.module.module"]._theme_load(self.website)
        parent.assert_called_once()
        self.assertEqual(self._count_triggers(), before + 1)

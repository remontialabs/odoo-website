# Copyright 2026 Daniel Cejudo Echeverry (RemontiaLabs)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).


def post_init_hook(env):
    """Schedule the localization of remote Google Fonts right after install."""
    env.ref("website_google_fonts_privacy.ir_cron_localize_google_fonts")._trigger()

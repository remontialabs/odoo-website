# Copyright 2026 Daniel Cejudo Echeverry (RemontiaLabs)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).


def post_init_hook(env):
    """Schedule the localization of remote Google Fonts right after install."""
    env["website"]._trigger_google_fonts_localization()

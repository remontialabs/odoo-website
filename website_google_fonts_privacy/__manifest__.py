# Copyright 2026 Daniel Cejudo Echeverry (RemontiaLabs)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
{
    "name": "Website Google Fonts Privacy",
    "summary": "Serve Google Fonts from your Odoo server instead of Google",
    "version": "18.0.1.0.0",
    "category": "Website",
    "website": "https://github.com/remontialabs/odoo-website",
    "author": "RemontiaLabs",
    "maintainers": ["DCEtech"],
    "license": "LGPL-3",
    "images": ["static/description/main_screenshot.png"],
    "development_status": "Beta",
    "depends": ["website"],
    "data": ["data/ir_cron.xml", "views/website_templates.xml"],
    "post_init_hook": "post_init_hook",
    "installable": True,
}

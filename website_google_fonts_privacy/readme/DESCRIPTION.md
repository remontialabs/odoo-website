Odoo Website adds a `preconnect` hint to `fonts.gstatic.com` on every page, even
when the website does not use any Google Font. Browsers act on that hint and open
a connection to Google, which receives the visitor's IP address without consent.

This module removes that hint.

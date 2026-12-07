Odoo Website makes visitors' browsers connect to Google Fonts in two ways:

- a `preconnect` hint to `fonts.gstatic.com`, added to every page even when the
  website uses no Google Font;
- the fonts themselves, imported from `fonts.googleapis.com` in the website CSS.
  A new Odoo 18 website does this out of the box, as its default fonts (Inter and
  Inter Tight) are served by Google. Many themes do the same.

Each connection sends the visitor's IP address to Google. In the EU, a German court
ruled that loading Google Fonts this way without the visitor's consent breaches
the GDPR (LG München I, judgment of 20 January 2022, 3 O 17493/20).

This module:

- removes the `preconnect` hint;
- serves from the Odoo server every Google Font the website still loads from
  Google, using Odoo's own "local Google Fonts" feature: the server downloads each
  font once and stores it as an attachment.

After that, displaying the website's fonts no longer requires visitors' browsers
to contact Google.

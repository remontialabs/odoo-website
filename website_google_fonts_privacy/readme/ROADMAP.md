- Odoo downloads weights 300, 400 and 700 (with italics) only. A font declared
  with other weights, such as 500 in Inter Tight, falls back to the closest
  available weight.
- The website editor still loads font previews from Google for logged-in users
  who edit the website. Visitors are not affected.
- Odoo 20.0 already adds the `preconnect` hint only when Google Fonts are used,
  and loads fonts in a different way: a 20.0 version would only need the font
  localization.

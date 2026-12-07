The module works on its own once installed:

1. On install, it schedules the action "Website: serve Google Fonts locally".
   About a minute later, the fonts the website still loads from Google are
   downloaded by the server and served by Odoo.
2. Each time a font is changed in the website editor or a theme is loaded, the
   action is scheduled again.
3. The action also runs once a day: it retries failed downloads and covers new
   websites.

To run it right away: activate the developer mode, go to *Settings > Technical >
Automation > Scheduled Actions*, open "Website: serve Google Fonts locally" and
click *Run Manually*.

To check the result, open the website in a private window with the browser
developer tools, *Network* tab: no request should go to `fonts.googleapis.com`
or `fonts.gstatic.com`, and the fonts should be served by your own domain.

Requirements and notes:

- When the action runs, the Odoo server needs outbound HTTPS access to
  `fonts.googleapis.com` and `fonts.gstatic.com`. If it is blocked, a warning is
  logged and the fonts keep being served by Google until a later run succeeds.
- Google Fonts are open source fonts, mostly under the SIL Open Font License 1.1.
  This module does not ship, modify or sell any font: each server downloads the
  fonts its own website uses. Each website remains responsible for complying with
  the license of the fonts it uses.

# guaranteedautoxpress.com

Website for Guaranteed Auto Xpress, 8110 White Settlement Rd. GitHub Pages serves this folder from `main`, so a push is live in a minute or two.

- Words, reviews and services: `tools/content.py`. Every claim there needs a source.
- Layout and pages: `tools/build.py`. Look: `style.css`. Booking and sign: `site.js`.
- Build, then check: `python tools/build.py` and `python tools/check.py`. Never edit the built pages by hand.
- `tools/old-urls.txt` lists the old Repair Shop Websites addresses. Each one forwards to the closest new page. Keep them.
- Update RATING and REVIEWS in `content.py` now and then to match the Google profile.

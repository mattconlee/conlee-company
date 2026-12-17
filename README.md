# The Conlee Company: concept site

A sample website for a fictional national commercial general contractor, built by Big Blue Web Services as a portfolio piece. The Conlee Company and everything about it (people, projects, figures and bids) is sample content. Photos are from Unsplash.

Live at https://construction.bigblueweb.com/

## What's in it

- 51 static pages: markets, services, projects, safety, qualifications, locations, careers, insights and contact.
- Owner tools: Delivery Method Advisor, Qualifications Room with a printable statement of qualifications (SOQ) builder, and a project explorer with a map view.
- Trade partner tools: eight-step prequalification application with save and resume, a bid board with filters, calendar files and intent to bid, plus bid alerts.
- Light and dark color schemes, responsive layouts, WCAG 2.2 AA target.
- Every form works in the browser and sends nothing. Saved progress stays in the browser's local storage.

## Layout

```
src/              Python build: data, templates and the brand mark
  build.py        Renders src/templates into site/
  data.py         Company, offices, services and markets
  projects.py     Case studies
  partners.py     Bids, jobs, insights and academy content
  brand.py        Logo and mark geometry
  templates/      Jinja2 templates
  images.py       One-time photo download and conversion helper
site/             The deployable static site
  assets/css/site.css   Hand-written, not generated
  assets/js/site.js     Hand-written, not generated
  .htaccess       404 page, caching, compression and security headers
```

## Build

Requires Python 3 and Jinja2.

```bash
pip install jinja2
```

```bash
cd src && python3 build.py
```

The build writes the HTML pages into `site/` and stamps the CSS and JavaScript links with a content hash, so browsers pick up changes right away.

## Preview

```bash
python3 -m http.server 8000 --directory site
```

Then open http://localhost:8000/.

## Deploy

Upload the contents of `site/` to the web root. The site is static and needs no server-side code. The 404 page uses root-relative links, so serve the site from the domain root.

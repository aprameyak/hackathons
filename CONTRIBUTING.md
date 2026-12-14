# Contributing

## Local setup

Python scripts live at the repo root. From the repository root:

```bash
python3 run_scrape.py
python3 .github/scripts/validate_listings.py
python3 .github/scripts/rebuild_readme.py
```

The site is the Next.js app in `webapp/`:

```bash
cd webapp
npm install
npm run dev
```

## Adding a hackathon

Add an entry under `hackathons:` in `hackathons.yml`. Each item needs a name, organizer, url, location, mode, and who it is open to.

```yaml
  - name: Example Hack
    organizer: Example University
    url: https://example.edu/hack
    location: College Park, MD
    mode: In-Person
    open_to: College
```

`listings.json` holds the scraped upcoming events. `.github/scripts/rebuild_readme.py` rebuilds the README table from `listings.json`.

Run `python3 .github/scripts/validate_listings.py` after editing listings.

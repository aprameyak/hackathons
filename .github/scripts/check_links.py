#!/usr/bin/env python3

import json
import subprocess
import time
from pathlib import Path
from urllib.parse import urlparse

import requests

LISTINGS_FILE = Path('listings.json')
README_FILE = Path('README.md')

REQUEST_DELAY = 0.75
REQUEST_TIMEOUT = 12

SKIP_DOMAINS = ['linkedin.com', 'instagram.com', 'facebook.com', 'twitter.com']


def skip_domain(url: str) -> bool:
    host = urlparse(url).hostname or ''
    return any(host == d or host.endswith('.' + d) for d in SKIP_DOMAINS)


def check_url(url: str) -> bool:
    if not url:
        return False
    if skip_domain(url):
        return True
    try:
        resp = requests.get(
            url,
            timeout=REQUEST_TIMEOUT,
            allow_redirects=True,
            headers={'User-Agent': 'Mozilla/5.0 (compatible; hackathon-link-checker/1.0)'},
        )
        return resp.status_code < 400
    except Exception:
        return False


def main():
    with open(LISTINGS_FILE) as f:
        listings = json.load(f)

    changed = False
    for entry in listings:
        url = entry.get('url', '').strip()
        if not url:
            continue

        is_live = check_url(url)
        time.sleep(REQUEST_DELAY)

        if not is_live:
            print(f'Marking closed: {entry["name"]}')
            entry['url'] = ''
            changed = True
        else:
            print(f'OK: {entry["name"]}')

    if changed:
        with open(LISTINGS_FILE, 'w') as f:
            json.dump(listings, f, indent=2)
            f.write('\n')
        subprocess.run(['python3', '.github/scripts/rebuild_readme.py'], check=True)
        print('Updated listings and README.')
    else:
        print('All links are live, no changes needed.')


if __name__ == '__main__':
    main()

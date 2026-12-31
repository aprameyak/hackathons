## Publish the tracker

The Cloudflare Worker named `hackathons` serves the static export at https://hackathons.aprameyakannan.com. The build reads `../listings.json` from the checkout. Rebuild and deploy after updating the listings.

Run from `webapp/` with Node 24 and a Cloudflare account authorized for the existing Worker.

```sh
npm install --no-package-lock
npm run build
npx wrangler deploy --dry-run
npx wrangler deploy
```

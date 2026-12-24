# Human and Faithful

The site at https://humanandfaithful.ai, in English and Spanish.

- `public/` holds the live site. Cloudflare publishes it automatically whenever `main` changes.
- `source/` holds the files and scripts used to build `public/`. They are not published.
- `wrangler.jsonc` tells Cloudflare which Worker to update (red-mouse-096b).

Text and guides are shared under CC BY-NC-SA 4.0. Photos, logos and quotes belong to their owners.

Updates go live automatically: push to `main` and Cloudflare deploys within a few minutes.

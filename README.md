# Foodics Subscription Portal (Internal)

Internal-facing demo of a subscription management system for Foodics, with three personas behind a role switcher:

- **Sales Rep** — build a subscription for a merchant (plan → add-ons → device licences → separate products) with a live, stacked price quote.
- **CS Agent** — single-screen console showing a merchant's subscription, SF/CR/VAT compliance, deal stage, and invoice history. Replaces the "Salesforce + getsolo" two-screen workflow.
- **Product / Admin** — edit the catalog: plans, add-ons, devices, separate products, and the 7-currency price matrix.

## What it demonstrates

1. **The 4 subscription layers stacking into one price** — Plan + Add-ons + Devices + Separate products, visualised in real time.
2. **Regional pricing** — 7 currencies (SAR, AED, EGP, KWD, JOD, USD, SHL-Sahel).
3. **Salesforce-first merchant onboarding** — sales rep enters the SF account number; the system pulls email, country, CR, VAT, legal identifier. If any required field is missing, the rep must complete it before invoicing is allowed.
4. **Salesforce deal-stage → merchant-facing status** (Discovery / Evaluation / Proposal / Contracting / Collection → Closed Won).
5. **Auto-invoice on "Collection"** plus mock payment capture.

## Running locally

```bash
pip install -r requirements.txt
python run.py
```

Open <http://localhost:8100>.

### Demo SF accounts

- `ACC-20001` — fully populated (Jumeirah Burger Co.)
- `ACC-20010` — missing VAT and Legal Identifier (Gulf Shawarma House) — exercises the completion gate
- `ACC-20011` — missing email + VAT + legal identifier

Any other SF account number returns a deterministically synthesised record for demo purposes.

## Deploying

Same pattern as the Org-Domain app. Supported targets:

- **Docker** — `docker build -t foodics-subs . && docker run -p 8100:8100 foodics-subs`
- **Railway** — uses `railway.json` (Dockerfile build).
- **Render** — uses `render.yaml`.
- **Nixpacks** — uses `nixpacks.toml`.
- **Heroku-style** — uses `Procfile`.

### Environment variables

| Var | Purpose | Default |
|-----|---------|---------|
| `PORT` | Port to bind | `8100` |
| `ENV` | Set to `development` to enable auto-reload | `production` |
| `FOODICS_SUBS_DB` | Absolute path to the SQLite file | `foodics_subscription_shared/subscriptions.db` |

### Persistence

SQLite lives at `foodics_subscription_shared/subscriptions.db`. On ephemeral-filesystem hosts (Railway, Render free tier) the DB is re-seeded on startup — expected for a demo.

For the connected "merchant portal" demo, set `FOODICS_SUBS_DB` on both apps to the same absolute path.

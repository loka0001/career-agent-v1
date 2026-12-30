# Commerce Revenue Autopilot

[![quality-gates](https://github.com/loka0001/career-agent-v1/actions/workflows/ci.yml/badge.svg)](https://github.com/loka0001/career-agent-v1/actions/workflows/ci.yml)

One workspace for a small online store that sells through chat: a shared inbox, a product catalog, orders and stock, and AI-drafted replies and posts grounded in the store's own data. The interface is Arabic (right to left) and English.

![Command center: conversations waiting for a reply, content to review and channels to set up](docs/images/command-center.png)

![Inbox with Arabic customer conversations and demo message buttons](docs/images/inbox.png)

![Product catalog with price and stock](docs/images/products.png)

*Screenshots are from the local demo with made-up data.*

## Why

Merchants who sell over WhatsApp and Instagram answer the same questions by hand, track stock in a sheet and lose sales in unread messages. An assistant only helps if it answers from real prices and stock, and if nothing goes out without the merchant's approval.

## What it does

- Accounts, two-factor authentication, team invitations, roles and per-store data isolation
- Connectors for Meta, WhatsApp, Shopify, WooCommerce and websites, with signed, deduplicated webhooks
- Catalog with variants and an inventory ledger; orders with cash-on-delivery checkout
- AI replies and content drafts with structured output, a budget, quotas and a circuit breaker

**Status:** the local demo runs end to end. The provider integrations are implemented and tested against fakes, but have not been verified here with live credentials. See [PRODUCTION_ACTIVATION.md](PRODUCTION_ACTIVATION.md).

## Run the demo

Python 3.11 to 3.13, Node.js 24 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync --all-groups --all-extras --locked
uv run python -m scripts.bootstrap_env     # creates .env and prints a one-time demo password
uv run python -m scripts.init_local        # creates and seeds a local SQLite database
npm --prefix web ci
uv run uvicorn app.main:app --reload --port 8000
# in a second terminal
npm --prefix web run dev
```

Open `http://127.0.0.1:5173` and sign in as `merchant@example.com`. The background worker is a separate process: `uv run python -m scripts.worker`.

## How it works

```mermaid
flowchart LR
  W[React app] --> A[FastAPI]
  P[Provider webhooks] --> A
  A --> D[(PostgreSQL / SQLite)]
  A --> Q[Durable job queue] --> K[Worker]
  K --> X[Meta / WhatsApp / Shopify / WooCommerce]
  A --> L[AI adapter: budget, quota, circuit breaker]
```

| Path | Contents |
|---|---|
| `app/` | API, services, domain rules, provider adapters |
| `web/` | React frontend |
| `alembic/` | Database migrations |
| `scripts/` | Setup, worker and verification |
| `tests/` | Backend tests |

## Test

```bash
uv run ruff check . && uv run mypy --strict app scripts && uv run pytest
npm --prefix web run lint && npm --prefix web test && npm --prefix web run build
```

CI also runs the migrations on PostgreSQL 17, a backup and restore drill, a dependency audit, a secret scan and container scans.

## Documentation

- [Full walkthrough](LMS_DOCUMENTATION/00_START_HERE.md)
- [Architecture](ARCHITECTURE.md)
- [Operations runbook](OPERATIONS_RUNBOOK.md) and [backup and restore](BACKUP_RESTORE.md)
- [Privacy and retention](PRIVACY_AND_RETENTION.md)
- [Arabic user guide](docs/ARABIC_USER_GUIDE.html)

## License

[MIT](LICENSE)

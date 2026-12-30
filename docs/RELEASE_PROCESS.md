# Release process

1. CI must be green: lint, types, tests, migrations, backup drill, dependency audit, secret and container scans.
2. Or run the same gates locally against a disposable PostgreSQL server:

   ```bash
   VERIFY_POSTGRES_URL=postgresql://... uv run python scripts/verify_all.py
   ```

3. Apply migrations in an explicit release job, deploy the web service and the worker, then run
   `python scripts/verify_deployment_smoke.py <url>`.

Never commit `.env` files or credentials. `scripts/verify_release.py` rejects them.

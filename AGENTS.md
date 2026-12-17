# Working on the storefront

- Follow [the storefront requirements](docs/requirements.md). Use integer cents.
- Work on feature branches from dev. Keep reviews read-only and invoke workflows explicitly.
- Run the README tests and git diff --check. Report skipped checks.
- Treat .orchestrator/ as a pinned dependency. Keep changes inside the storefront unless updating the pin explicitly. Never commit local overrides or generated files.

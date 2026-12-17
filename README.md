# agents-orchestrator-demo
A sample Python storefront demonstrating AI-assisted code review, testing and feature development with Agents Orchestrator.

## Run locally

Use Git and Python 3.11 or newer. Clone the project with its pinned toolkit dependency.

```sh
git clone --recurse-submodules https://github.com/CarlPatel/agents-orchestrator-demo.git
cd agents-orchestrator-demo
git submodule status
```

For an existing checkout, run `git submodule update --init --recursive` after switching revisions. The toolkit is pinned at `.orchestrator/`. The storefront runs offline without installing or invoking it.

```sh
python3 -m venv .venv
source .venv/bin/activate
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Try a checkout

Two $12.50 items cost $30 including shipping. All amounts are in cents.

```sh
PYTHONPATH=src python - <<'PY'
from storefront.cart import LineItem
from storefront.pricing import checkout_total

print(checkout_total([LineItem(1250, 2)]))  # 3000
PY
```

See the [storefront requirements](docs/requirements.md) for pricing rules.

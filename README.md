# liccheck

> Tiny Python license compliance checker for CI. Zero deps, offline DB, JSON-friendly.

```
$ liccheck .
liccheck v0.1.0 — /Users/elon/myproject
  policy: allow=['permissive', 'public-domain', 'weak-copyleft'] deny=['copyleft']
  findings:
  ✓ requests                       Apache-2.0           permissive     allow
  ✓ click                          BSD-3-Clause         permissive     allow
  ✗ some-gpl-pkg                   GPL-3.0              copyleft       deny

  2 allow, 1 deny, 0 unknown  (clean=False)
# exit code 2 → CI fails
```

## Why

Most license-check tools are heavy: they call out to PyPI, need a network connection, or require
massive databases. `liccheck` is intentionally minimal — it ships an offline DB of ~50 common
Python packages, parses `pyproject.toml` / `requirements.txt`, and exits with a CI-friendly
code:

| Code | Meaning                                         |
|------|-------------------------------------------------|
| 0    | All declared deps are allow-listed              |
| 1    | At least one unknown package (not in offline DB)|
| 2    | At least one package in the deny list           |

## Install

```bash
pip install liccheck
```

## Usage

```bash
liccheck .                        # scan current dir
liccheck . --json                 # machine-readable
liccheck . --quiet                # exit code only
liccheck . --allow-unknown        # treat unknown as non-fail
liccheck . --policy policy.json   # custom allow/deny
```

### Policy file

```json
{
  "allow": ["permissive", "public-domain"],
  "deny":  ["copyleft", "weak-copyleft", "unknown"]
}
```

## Development

```bash
git clone https://github.com/openclawyhwang-hub/tGD-products/liccheck
cd liccheck
PYTHONPATH=src pytest -v
```

## License

MIT

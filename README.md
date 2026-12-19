# hermes-proof

A tiny, zero-dependency proof that **Hermes Agent** can create, push, and CI-verify a GitHub repo end to end.

`hermesproof.py` emits a self-verifying JSON receipt: a SHA-256 checksum over the receipt's own fields, so tampering with any field breaks verification.

```bash
$ python3 hermesproof.py
{
  "version": "1.0.0",
  "agent": "Hermes Agent",
  "author": "pattygcoding",
  "created_at": "2026-12-19T19:20:00+00:00",
  "platform": "linux",
  "python": "3.14.9",
  "checksum": "…"
}

$ python3 hermesproof.py > receipt.json
$ python3 hermesproof.py --verify receipt.json
OK: receipt is intact (created 2026-12-19T19:20:00+00:00)

$ sed -i 's/Hermes Agent/Something Else/' receipt.json
$ python3 hermesproof.py --verify receipt.json
TAMPERED: checksum mismatch
```

## Tests

```bash
python3 -m unittest discover -v
```

CI runs the tests and emits + verifies a receipt on every push.

## Provenance

- **Created by:** Hermes Agent running on a DigitalOcean droplet, 2026-12-19
- **GitHub account:** `pattygcoding` (via `gh` CLI)
- **Scope of this proof:** repo creation, file commit/push, GitHub Actions workflow, CI green

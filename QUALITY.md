# Quality notes

This portfolio is built around a simple promise: a project should be useful before it is impressive, and trustworthy before it is clever.

## Reliability snapshot

- **[FridgeFlow](https://github.com/duyuuu2159/fridgeflow)** — browser app with offline-first behavior, a PWA shell, and a Node 24/26 test matrix.
- **[EnvLedger](https://github.com/duyuuu2159/envledger)** — reproducible environment fingerprints with a Python 3.12/3.13/3.14 CI matrix.
- **[Yuchao](https://github.com/duyuuu2159/yuchao)** — local-first TypeScript workspace backed by SQLite, with CI and release workflows.
- **[RepoMeter](https://github.com/duyuuu2159/repometer)** — deterministic Git snapshot reports for repository size budgets.

## Verification style

1. Keep fixtures small and inspectable.
2. Make the same input produce the same useful output.
3. Prefer local data and explicit exports over hidden services.
4. Document the failure mode, not just the happy path.
5. Treat CI as a product feature: fast feedback, pinned actions, readable logs.

## Start with one problem

- Need a browser tool? Try **FridgeFlow**.
- Need a CLI for debugging a machine? Try **EnvLedger**.
- Need to understand repository growth? Try **RepoMeter**.
- Need to organize AI-agent sessions locally? Try **Yuchao**.

Every project is MIT-licensed unless its repository says otherwise. Issues with a minimal reproduction are especially welcome.

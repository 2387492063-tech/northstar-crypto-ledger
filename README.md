# Northstar Crypto Ledger

Low-variance paper-trading bot for the make.fun bounty `predicted-crypto-week-02` on predicted.gg.
Crypto spot (no perpetuals, no leverage) only, small fixed-size orders, slow rotation, daily-loss
circuit breaker, flatten before race end. Ranked by MPPM(gamma=10), so the
strategy optimises steady risk-adjusted return over raw profit.

- Entrypoint: `main.py` (copies `PREDICTED.json` to `/output/PREDICTED.json`)
- Every race order tagged `mf1.<commit8>.<n>`
- Paper trading only; API key via `CT_API_KEY` environment variable, never committed
- Avatar: `avatar.png`

MIT licensed.

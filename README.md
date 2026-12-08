# AIxTech Crypto Trading System v127

> Enhanced paper-only automated cryptocurrency trading information system with advanced multi-factor adaptive strategies per asset class (RSI, MACD, Bollinger %B, Donchian channel position, CCI, Stochastic, Williams %R, Momentum/ROC, ADX proxy, Parabolic SAR direction proxy, multi-horizon EMA 9/21/50/200 confirmation, enhanced volume delta and liquidity proxies, adaptive volatility and regime thresholds with volume/trend/SAR confirmation). Advanced anomaly detection and strengthened zero-trust cyber and data security architecture including expanded redaction, differential privacy noise stubs, and improved rate limiting. Research and educational purposes only.

**Disclaimer:** No live order execution, no withdrawal permissions, no financial advice. Cryptocurrency trading involves substantial risk of loss. This is a paper-only information and signal system.

## Overview
Builds on previous versions (v11–v126) and AI coding-agent harness patterns from zeekiankok92. v127 enhancements include:

- Refined asset-class strategies with Donchian channels, Parabolic SAR proxy, Momentum, enhanced multi-horizon confirmation + SAR alignment, adaptive regime detection (vol + trend persistence + volume confirmation), volume/liquidity weighting
- Advanced risk gates with multi-stat, residual, correlation, autocorrelation, entropy, spectral, and channel-normalized anomaly vetoes + circuit-breaker stubs
- Strengthened zero-trust security: expanded secret redaction (API keys, tokens, private keys, 0x/ETH/BTC/SOL/TRON patterns, JWTs, AWS/Google/Stripe/hex keys, mnemonics, exchange-style keys, long secrets), HMAC-signed Merkle audit logs with key rotation notes, adaptive token-bucket rate limiting with burst and asset-class awareness, differential privacy noise stubs for sensitive outputs, input validation, optional encryption stubs, and circuit-breaker patterns
- Synthetic data mode by default for CI and safe agent development
- CI gates (tests, basic security checks)

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m crypto_trading demo
PYTHONPATH=src python -m crypto_trading demo --asset-class mid_alt
PYTHONPATH=src python -m crypto_trading demo --asset-class perp
PYTHONPATH=src python -m crypto_trading demo --asset-class high_vol
PYTHONPATH=src python -m crypto_trading demo --asset-class defi
```

## Architecture
See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Strategies
See [docs/trading-strategies.md](docs/trading-strategies.md).

## Security
See [SECURITY.md](SECURITY.md).

## Licence
MIT

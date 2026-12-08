from src.crypto_trading.security import redact_secrets, RateLimiter

def test_redact():
    text = "api_key=sk-abcdefghijklmnopqrstuvwxyz123456 and 0x1234567890abcdef1234567890abcdef12345678"
    redacted = redact_secrets(text)
    assert "sk-" not in redacted
    assert "0x" not in redacted or "REDACTED" in redacted

def test_rate_limiter():
    rl = RateLimiter(capacity=2, refill_rate=0.1)
    assert rl.allow()
    assert rl.allow()
    assert not rl.allow()  # depleted

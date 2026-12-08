import pandas as pd
import numpy as np
from src.crypto_trading.strategies import generate_signals

def test_generate_signals_basic():
    n = 100
    close = 100 + np.cumsum(np.random.randn(n))
    df = pd.DataFrame({
        "close": close,
        "high": close + 1,
        "low": close - 1,
        "volume": np.ones(n) * 1000
    })
    signals = generate_signals(df, "major")
    assert isinstance(signals, list)
    assert len(signals) >= 0

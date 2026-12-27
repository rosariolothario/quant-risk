from yfinance_ta_patterns import MarketDataLoader, AIPatternScorer

data = MarketDataLoader("EURGBP=X", period="2y", interval="1d").get_data()
scorer = AIPatternScorer(data)
signals = scorer.score_all_active(min_confidence=0.60)

for sig in signals:
    print(f"Pattern: {sig.pattern_name}")
    print(f"Confidence: {sig.confidence*100:.1f}% | Action: {sig.action}")
    if sig.setup:
        print(f"Entry: {sig.setup.entry_price:.4f}")
        print(f"Stop Loss: {sig.setup.stop_loss:.4f}")
        print(f"Target: {sig.setup.take_profit_1:.4f}")

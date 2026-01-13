import pandas as pd
import numpy as np

def run_backtest(file_path):
    df = pd.read_csv(file_path)

    df['market_returns'] = df['close'].pct_change()
    
    df['trade_signal'] = df['signal'].shift(1)
    
    df['position'] = df['trade_signal'].map({'BULLISH': 1, 'BEARISH': 0, 'HOLD': 0}).fillna(0)
    
    df['strategy_returns'] = df['position'] * df['market_returns']
    
    df['cum_market_growth'] = (1 + df['market_returns']).cumprod()
    df['cum_strategy_growth'] = (1 + df['strategy_returns']).cumprod()
    
    final_market_roi = (df['cum_market_growth'].iloc[-1] - 1) * 100
    final_strategy_roi = (df['cum_strategy_growth'].iloc[-1] - 1) * 100
    
    print("--- Backtest Results (Last 100 Hours) ---")
    print(f"Market Return (Buy & Hold): {final_market_roi:.2f}%")
    print(f"Strategy Return: {final_strategy_roi:.2f}%")
    
    if final_strategy_roi > final_market_roi:
        print("✅ Result: Strategy outperformed the market!")
    else:
        print("❌ Result: Strategy underperformed the market.")
        
    return df

if __name__ == "__main__":
    results = run_backtest('btc_history.csv')
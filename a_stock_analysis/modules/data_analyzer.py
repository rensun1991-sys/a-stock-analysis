import pandas as pd
import numpy as np

class DataAnalyzer:
    def __init__(self, df):
        self.df = df.copy()
    
    def calculate_ma(self, periods=[5, 10, 20, 60, 120, 250]):
        for period in periods:
            self.df[f'ma{period}'] = self.df['close'].rolling(period).mean()
        return self.df
    
    def calculate_macd(self, fast_period=12, slow_period=26, signal_period=9):
        exp1 = self.df['close'].ewm(span=fast_period, adjust=False).mean()
        exp2 = self.df['close'].ewm(span=slow_period, adjust=False).mean()
        self.df['macd'] = exp1 - exp2
        self.df['signal'] = self.df['macd'].ewm(span=signal_period, adjust=False).mean()
        self.df['hist'] = self.df['macd'] - self.df['signal']
        return self.df
    
    def calculate_rsi(self, period=14):
        delta = self.df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        self.df['rsi'] = 100 - (100 / (1 + rs))
        return self.df
    
    def calculate_bollinger_bands(self, period=20, num_std=2):
        self.df['bb_mid'] = self.df['close'].rolling(period).mean()
        self.df['bb_std'] = self.df['close'].rolling(period).std()
        self.df['bb_upper'] = self.df['bb_mid'] + (self.df['bb_std'] * num_std)
        self.df['bb_lower'] = self.df['bb_mid'] - (self.df['bb_std'] * num_std)
        return self.df
    
    def calculate_kdj(self, n=9, m1=3, m2=3):
        low_list = self.df['low'].rolling(n).min()
        high_list = self.df['high'].rolling(n).max()
        rsv = (self.df['close'] - low_list) / (high_list - low_list) * 100
        self.df['k'] = rsv.ewm(alpha=1/m1, adjust=False).mean()
        self.df['d'] = self.df['k'].ewm(alpha=1/m2, adjust=False).mean()
        self.df['j'] = 3 * self.df['k'] - 2 * self.df['d']
        return self.df
    
    def calculate_volume_ma(self, periods=[5, 20]):
        for period in periods:
            self.df[f'vol_ma{period}'] = self.df['vol'].rolling(period).mean()
        return self.df
    
    def get_analysis_summary(self):
        summary = {
            'latest_price': float(self.df['close'].iloc[-1]),
            'price_change': float(self.df['close'].iloc[-1] - self.df['close'].iloc[-2]),
            'price_change_percent': float((self.df['close'].iloc[-1] - self.df['close'].iloc[-2]) / self.df['close'].iloc[-2] * 100),
            'volume': float(self.df['vol'].iloc[-1]),
            'avg_volume_5d': float(self.df['vol'].tail(5).mean()),
            'avg_volume_20d': float(self.df['vol'].tail(20).mean())
        }
        
        if 'ma5' in self.df.columns:
            summary['ma5'] = float(self.df['ma5'].iloc[-1])
            summary['ma20'] = float(self.df['ma20'].iloc[-1])
            summary['ma60'] = float(self.df['ma60'].iloc[-1])
        
        if 'rsi' in self.df.columns:
            summary['rsi'] = float(self.df['rsi'].iloc[-1])
        
        return summary
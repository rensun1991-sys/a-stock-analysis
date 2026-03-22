import backtrader as bt
import pandas as pd

class MA_Cross_Strategy(bt.Strategy):
    params = (
        ('fast_period', 5),
        ('slow_period', 20),
    )
    
    def __init__(self):
        self.fast_ma = bt.indicators.SimpleMovingAverage(self.datas[0].close, period=self.params.fast_period)
        self.slow_ma = bt.indicators.SimpleMovingAverage(self.datas[0].close, period=self.params.slow_period)
        self.crossover = bt.indicators.CrossOver(self.fast_ma, self.slow_ma)
    
    def next(self):
        if not self.position:
            if self.crossover > 0:
                self.buy()
        else:
            if self.crossover < 0:
                self.sell()

class MACD_Strategy(bt.Strategy):
    params = (
        ('fast_period', 12),
        ('slow_period', 26),
        ('signal_period', 9),
    )
    
    def __init__(self):
        self.macd = bt.indicators.MACD(
            self.datas[0].close,
            period_me1=self.params.fast_period,
            period_me2=self.params.slow_period,
            period_signal=self.params.signal_period
        )
    
    def next(self):
        if not self.position:
            if self.macd.macd[0] > self.macd.signal[0] and self.macd.macd[-1] <= self.macd.signal[-1]:
                self.buy()
        else:
            if self.macd.macd[0] < self.macd.signal[0] and self.macd.macd[-1] >= self.macd.signal[-1]:
                self.sell()

class RSI_Strategy(bt.Strategy):
    params = (
        ('period', 14),
        ('overbought', 70),
        ('oversold', 30),
    )
    
    def __init__(self):
        self.rsi = bt.indicators.RelativeStrengthIndex(period=self.params.period)
    
    def next(self):
        if not self.position:
            if self.rsi[0] < self.params.oversold:
                self.buy()
        else:
            if self.rsi[0] > self.params.overbought:
                self.sell()

class BollingerBands_Strategy(bt.Strategy):
    params = (
        ('period', 20),
        ('devfactor', 2),
    )
    
    def __init__(self):
        self.bb = bt.indicators.BollingerBands(
            self.datas[0].close,
            period=self.params.period,
            devfactor=self.params.devfactor
        )
    
    def next(self):
        if not self.position:
            if self.datas[0].close[0] < self.bb.lines.bot[0]:
                self.buy()
        else:
            if self.datas[0].close[0] > self.bb.lines.top[0]:
                self.sell()

class Backtester:
    def __init__(self):
        pass
    
    def run_backtest(self, df, strategy_name, params=None, initial_cash=100000):
        cerebro = bt.Cerebro()
        cerebro.broker.set_cash(initial_cash)
        
        data = bt.feeds.PandasData(
            dataname=df,
            datetime='trade_date',
            open='open',
            high='high',
            low='low',
            close='close',
            volume='vol',
            openinterest=None
        )
        
        cerebro.adddata(data)
        
        if strategy_name == 'MA_Cross':
            if params:
                cerebro.addstrategy(MA_Cross_Strategy, **params)
            else:
                cerebro.addstrategy(MA_Cross_Strategy)
        elif strategy_name == 'MACD':
            if params:
                cerebro.addstrategy(MACD_Strategy, **params)
            else:
                cerebro.addstrategy(MACD_Strategy)
        elif strategy_name == 'RSI':
            if params:
                cerebro.addstrategy(RSI_Strategy, **params)
            else:
                cerebro.addstrategy(RSI_Strategy)
        elif strategy_name == 'BollingerBands':
            if params:
                cerebro.addstrategy(BollingerBands_Strategy, **params)
            else:
                cerebro.addstrategy(BollingerBands_Strategy)
        
        cerebro.addanalyzer(bt.analyzers.SharpeRatio, _name='sharpe')
        cerebro.addanalyzer(bt.analyzers.DrawDown, _name='drawdown')
        cerebro.addanalyzer(bt.analyzers.Returns, _name='returns')
        
        results = cerebro.run()
        strategy = results[0]
        
        sharpe = strategy.analyzers.sharpe.get_analysis()
        drawdown = strategy.analyzers.drawdown.get_analysis()
        returns = strategy.analyzers.returns.get_analysis()
        
        backtest_result = {
            'initial_cash': initial_cash,
            'final_cash': cerebro.broker.getvalue(),
            'total_return': (cerebro.broker.getvalue() - initial_cash) / initial_cash * 100,
            'sharpe_ratio': sharpe.get('sharperatio', 0),
            'max_drawdown': drawdown.get('max', {}).get('drawdown', 0),
            'return_rate': returns.get('rtot', 0) * 100
        }
        
        return backtest_result
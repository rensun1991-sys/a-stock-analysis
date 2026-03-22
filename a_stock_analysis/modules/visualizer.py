import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
import plotly.graph_objects as go

class Visualizer:
    def __init__(self):
        pass
    
    def plot_kline(self, df, title='K线图'):
        fig = go.Figure()
        
        fig.add_trace(go.Candlestick(
            x=df.index,
            open=df['open'],
            high=df['high'],
            low=df['low'],
            close=df['close'],
            name='K线'
        ))
        
        if 'ma5' in df.columns:
            fig.add_trace(go.Scatter(
                x=df.index,
                y=df['ma5'],
                mode='lines',
                name='MA5',
                line=dict(color='blue', width=1)
            ))
        
        if 'ma20' in df.columns:
            fig.add_trace(go.Scatter(
                x=df.index,
                y=df['ma20'],
                mode='lines',
                name='MA20',
                line=dict(color='green', width=1)
            ))
        
        if 'ma60' in df.columns:
            fig.add_trace(go.Scatter(
                x=df.index,
                y=df['ma60'],
                mode='lines',
                name='MA60',
                line=dict(color='red', width=1)
            ))
        
        fig.update_layout(
            title=title,
            xaxis_title='日期',
            yaxis_title='价格',
            xaxis_rangeslider_visible=False,
            width=1000,
            height=600
        )
        
        return fig
    
    def plot_macd(self, df, title='MACD'):
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df['macd'],
            mode='lines',
            name='MACD',
            line=dict(color='blue', width=1)
        ))
        
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df['signal'],
            mode='lines',
            name='Signal',
            line=dict(color='red', width=1)
        ))
        
        fig.add_trace(go.Bar(
            x=df.index,
            y=df['hist'],
            name='Histogram',
            marker_color='green' if df['hist'].iloc[-1] > 0 else 'red'
        ))
        
        fig.update_layout(
            title=title,
            xaxis_title='日期',
            yaxis_title='值',
            width=1000,
            height=300
        )
        
        return fig
    
    def plot_rsi(self, df, title='RSI'):
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df['rsi'],
            mode='lines',
            name='RSI',
            line=dict(color='purple', width=1)
        ))
        
        fig.add_hline(y=70, line=dict(color='red', width=1, dash='dash'), name='超买线')
        fig.add_hline(y=30, line=dict(color='green', width=1, dash='dash'), name='超卖线')
        
        fig.update_layout(
            title=title,
            xaxis_title='日期',
            yaxis_title='RSI值',
            yaxis_range=[0, 100],
            width=1000,
            height=300
        )
        
        return fig
    
    def plot_bollinger_bands(self, df, title='布林带'):
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df['close'],
            mode='lines',
            name='收盘价',
            line=dict(color='blue', width=1)
        ))
        
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df['bb_upper'],
            mode='lines',
            name='上轨',
            line=dict(color='red', width=1, dash='dash')
        ))
        
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df['bb_mid'],
            mode='lines',
            name='中轨',
            line=dict(color='green', width=1)
        ))
        
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df['bb_lower'],
            mode='lines',
            name='下轨',
            line=dict(color='red', width=1, dash='dash')
        ))
        
        fig.update_layout(
            title=title,
            xaxis_title='日期',
            yaxis_title='价格',
            width=1000,
            height=400
        )
        
        return fig
    
    def plot_volume(self, df, title='成交量'):
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=df.index,
            y=df['vol'],
            name='成交量',
            marker_color='orange'
        ))
        
        if 'vol_ma5' in df.columns:
            fig.add_trace(go.Scatter(
                x=df.index,
                y=df['vol_ma5'],
                mode='lines',
                name='VOL_MA5',
                line=dict(color='blue', width=1)
            ))
        
        if 'vol_ma20' in df.columns:
            fig.add_trace(go.Scatter(
                x=df.index,
                y=df['vol_ma20'],
                mode='lines',
                name='VOL_MA20',
                line=dict(color='green', width=1)
            ))
        
        fig.update_layout(
            title=title,
            xaxis_title='日期',
            yaxis_title='成交量',
            width=1000,
            height=300
        )
        
        return fig
    
    def plot_summary(self, summary):
        fig = go.Figure(data=[go.Table(
            header=dict(values=['指标', '值'], fill_color='paleturquoise', align='left'),
            cells=dict(values=[
                list(summary.keys()),
                [f"{v:.2f}" if isinstance(v, float) else v for v in summary.values()]
            ], fill_color='lavender', align='left')
        )])
        
        fig.update_layout(
            title='分析摘要',
            width=600,
            height=400
        )
        
        return fig
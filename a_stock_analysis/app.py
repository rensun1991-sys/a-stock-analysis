import streamlit as st
import pandas as pd
import numpy as np
from modules.data_fetcher import DataFetcher
from modules.data_analyzer import DataAnalyzer
from modules.visualizer import Visualizer
from modules.backtester import Backtester
import os

st.set_page_config(
    page_title='A股分析软件',
    page_icon='📈',
    layout='wide'
)

st.title('A股分析软件 (深度版)')

@st.cache_resource
def get_data_fetcher():
    return DataFetcher()

@st.cache_data
def get_stock_list():
    fetcher = get_data_fetcher()
    try:
        stock_list = pd.read_csv(os.path.join(os.path.dirname(__file__), 'data', 'stock_list.csv'), encoding='utf-8-sig')
    except:
        stock_list = fetcher.get_stock_list()
    return stock_list

stock_list = get_stock_list()

col1, col2 = st.columns(2)

with col1:
    stock_name = st.selectbox('选择股票', stock_list['name'].tolist())
    stock_code = stock_list[stock_list['name'] == stock_name]['ts_code'].iloc[0]
    
    start_date = st.date_input('开始日期', value=pd.to_datetime('2023-01-01'))
    end_date = st.date_input('结束日期', value=pd.to_datetime('2024-01-01'))

with col2:
    indicator_options = st.multiselect(
        '选择技术指标',
        ['移动平均线', 'MACD', 'RSI', '布林带', 'KDJ', '成交量均线']
    )
    
    strategy_options = st.selectbox(
        '选择回测策略',
        ['移动平均线交叉', 'MACD', 'RSI', '布林带']
    )

if st.button('开始分析'):
    fetcher = get_data_fetcher()
    
    try:
        df = fetcher.get_stock_data(stock_code, start_date.strftime('%Y%m%d'), end_date.strftime('%Y%m%d'))
        
        if not df.empty:
            analyzer = DataAnalyzer(df)
            
            if '移动平均线' in indicator_options:
                analyzer.calculate_ma()
            if 'MACD' in indicator_options:
                analyzer.calculate_macd()
            if 'RSI' in indicator_options:
                analyzer.calculate_rsi()
            if '布林带' in indicator_options:
                analyzer.calculate_bollinger_bands()
            if 'KDJ' in indicator_options:
                analyzer.calculate_kdj()
            if '成交量均线' in indicator_options:
                analyzer.calculate_volume_ma()
            
            analyzed_df = analyzer.df
            summary = analyzer.get_analysis_summary()
            
            visualizer = Visualizer()
            
            st.subheader(f'{stock_name} ({stock_code}) 分析结果')
            
            col3, col4 = st.columns([3, 1])
            with col3:
                kline_fig = visualizer.plot_kline(analyzed_df, f'{stock_name} K线图')
                st.plotly_chart(kline_fig)
            with col4:
                summary_fig = visualizer.plot_summary(summary)
                st.plotly_chart(summary_fig)
            
            if 'MACD' in indicator_options:
                macd_fig = visualizer.plot_macd(analyzed_df)
                st.plotly_chart(macd_fig)
            
            if 'RSI' in indicator_options:
                rsi_fig = visualizer.plot_rsi(analyzed_df)
                st.plotly_chart(rsi_fig)
            
            if '布林带' in indicator_options:
                bb_fig = visualizer.plot_bollinger_bands(analyzed_df)
                st.plotly_chart(bb_fig)
            
            volume_fig = visualizer.plot_volume(analyzed_df)
            st.plotly_chart(volume_fig)
            
            st.subheader('策略回测结果')
            backtester = Backtester()
            
            strategy_map = {
                '移动平均线交叉': 'MA_Cross',
                'MACD': 'MACD',
                'RSI': 'RSI',
                '布林带': 'BollingerBands'
            }
            
            backtest_result = backtester.run_backtest(df, strategy_map[strategy_options])
            
            backtest_df = pd.DataFrame([backtest_result])
            st.dataframe(backtest_df)
            
            st.success('分析完成！')
        else:
            st.error('未获取到数据，请检查日期范围')
    except Exception as e:
        st.error(f'分析失败：{str(e)}')

st.sidebar.title('关于')
st.sidebar.info(
    'A股分析软件 (深度版)\n\n'
    '功能特点：\n'
    '- 股票数据获取与分析\n'
    '- 多种技术指标计算\n'
    '- 实时数据可视化\n'
    '- 交易策略回测\n'
    '- 自定义分析周期\n\n'
    '数据来源：tushare\n'
    '版本：1.0.0'
)
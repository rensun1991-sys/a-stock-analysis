import tushare as ts
import pandas as pd
import os

class DataFetcher:
    def __init__(self):
        self.pro = ts.pro_api()
        self.data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
        os.makedirs(self.data_dir, exist_ok=True)
    
    def get_stock_list(self):
        stock_basic = self.pro.stock_basic(exchange='', list_status='L', fields='ts_code,symbol,name,area,industry,list_date')
        stock_basic.to_csv(os.path.join(self.data_dir, 'stock_list.csv'), index=False, encoding='utf-8-sig')
        return stock_basic
    
    def get_stock_data(self, ts_code, start_date, end_date):
        df = self.pro.daily(ts_code=ts_code, start_date=start_date, end_date=end_date)
        df = df.sort_values('trade_date')
        df['trade_date'] = pd.to_datetime(df['trade_date'])
        df.set_index('trade_date', inplace=True)
        return df
    
    def get_index_data(self, ts_code, start_date, end_date):
        df = self.pro.index_daily(ts_code=ts_code, start_date=start_date, end_date=end_date)
        df = df.sort_values('trade_date')
        df['trade_date'] = pd.to_datetime(df['trade_date'])
        df.set_index('trade_date', inplace=True)
        return df
    
    def get_basic_info(self, ts_code):
        df = self.pro.fina_indicator(ts_code=ts_code, period='20231231', fields='ts_code,eps,roe,total_revenue,net_profit')
        return df
    
    def get_financial_data(self, ts_code, start_date, end_date):
        df = self.pro.income(ts_code=ts_code, start_date=start_date, end_date=end_date, fields='ts_code,end_date,revenue,total_profit,net_profit')
        return df
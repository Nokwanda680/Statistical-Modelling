import pandas as pd
import numpy as np
import matplotlib as plt
from statsmodels.tsa.seasonal import seasonal_decompose,STL
from statsmodels.tsa.stattools import adfuller

df = pd.read_csv('Retailsense_Staging2.csv')

df['Date'] = pd.to_datetime(df['Date'])
df = df.set_index('Date').sort_index()

#Convert Quantity to int
df['Quantity']=pd.to_numeric(df['Quantity'],errors='coerce').astype('Int64')
#Convert Price to float(decima)
df['Price']=pd.to_numeric(df['Price'],errors='coerce')
df['Revenue'] = df['Price'] * df['Quantity']
df

ts_daily = df['Revenue'].resample('D').sum()
ts_monthly = df['Revenue'].resample('ME').sum()
ts_monthly.plot(title='RetailSense Monthly Revenue')













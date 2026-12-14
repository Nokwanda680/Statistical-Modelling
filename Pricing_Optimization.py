# 1.0 Import liabraries & data
#------------------------------

#Data Analysis
import pandas as pd
import numpy as np

#Modelling 
import statsmodels.api as sm
from pygam import GAM,ExpectileGAM, s, l,f
from sklearn.preprocessing import LabelEncoder

#Visualization
import plotly.express as px
from plotnine import * 
import pytimetk as tk
import textwrap

#Load Data
data = pd.read_csv('Retailsense_Staging2.csv')

data 

data.describe(include='all').T

#2.0 Data Preparation
#------------------------

#Convert Quantity to int
data['Quantity']=pd.to_numeric(data['Quantity'],errors='coerce').astype('Int64')
#Convert Price to float(decima)
data['Price']=pd.to_numeric(data['Price'],errors='coerce')
data['Revenue'] = data['Price'] * data['Quantity']

data

# 3.0 Exploratory Data Analysis
#-------------------------------------

#Trends:Price vs Quantity

#Clean the data
data_clean=data[(data['Quantity'] > 0) & (data['Price'] > 0)]

q_limit=data_clean['Quantity'].quantile(0.99)
p_limit=data_clean['Price'].quantile(0.99)

data_clean=data_clean[(data_clean['Quantity']
 <= q_limit) & (data_clean['Price'] <= p_limit)]


#Create the graph
fig = px.scatter(
    data_clean,
    x='Price',
    y='Quantity',
    color='Country',
    opacity=0.6,
    trendline="lowess",
    trendline_color_override="blue",
    template="none",
    title='Country Sales: Price vs Quantity Analysis',
    width=800,
    height=600,
).update_traces(
    marker=dict(size=7),
    hoverlabel=dict(font=dict(size=10)),
).update_layout(
    legend_title_text='Country',
    title_font=dict(size=16),
    legend_font=dict(size=10),
).update_xaxes(
    title_text='Price',
    title_font=dict(size=10),
    tickfont=dict(size=10),
).update_yaxes(
     title_text='Quantity',
    title_font=dict(size=10),
    tickfont=dict(size=10),
)
    
fig

# 4.0 Seasonal Analysis
#---------------------------

#Inform pandas the date column contains real dates
data_clean['Date']=pd.to_datetime(data_clean['Date'], format='mixed')

#Add the month column
data_clean['Month']=data_clean['Date'].dt.month_name()

#Add the season column
seasons = {
    12: 'Summer', 1:'Summer',  2: 'Summer',
    3:  'Automn', 4:'Automn' , 5: 'Automn',
    6:  'Winter', 7:'Winter' , 8:'Winter',
    9:  'Spring' ,10:'Spring' ,11: 'Spring'
}
data_clean['Season']=data_clean['Date'].dt.month.map(seasons)

data_clean[['Date' , 'Month' , 'Season']].head()

data_clean

#Scatter plot

fig = px.scatter(
    data_clean,
    x='Price',
    y='Quantity',
    color='Season',
    facet_col='Country',
    facet_col_wrap=2,
    facet_col_spacing=0.01,
    facet_row_spacing=0.01,
    opacity=0.6,
    trendline="lowess",
    trendline_color_override='blue',
    template='plotly_white',
    title='Country Sales: Seasonal Analysis',
    width=800,
    height=600,
).update_traces(
    marker=dict(size=7),
    hoverlabel=dict(font=dict(size=10)),
).update_layout(
    legend_title_text='Country',
    title_font=dict(size=16),
    legend_font=dict(size=10),
).update_xaxes(
    title_text='Price',
    title_font=dict(size=10),
    tickfont=dict(size=10),
    matches=None,
).update_yaxes(
     title_text='Quantity',
    title_font=dict(size=10),
    tickfont=dict(size=10),
    matches=None,
)

fig.update_layout(
    height=3200,
    legend_title_text="Season"
)
fig.update_xaxes(title_text="")
fig.update_yaxes(title_text="")

# 5.0 Modelling seasonal impact
#------------------------------

df_encoded=data_clean.copy()
df_encoded=pd.get_dummies(df_encoded, columns=['Season' , 'Country'],
drop_first = True)

colnames_season = df_encoded.columns[df_encoded.columns.str.startswith ('Season')].tolist()

df_encoded[colnames_season] = df_encoded[colnames_season].astype(int)

colnames_Country= df_encoded.columns[df_encoded.columns.str.startswith ('Country')].tolist()

df_encoded[colnames_Country] = df_encoded[colnames_Country].astype(int)

df_encoded

X=df_encoded[['Price'] + colnames_season + colnames_Country]
X=sm.add_constant(X, has_constant='add') #Add a constant to the model (intercept)
y=df_encoded['Quantity']

model =sm.OLS(y,X).fit()

model.summary()

model.params

params_df=pd.DataFrame(model.params).T
params_df

np.log((params_df['Season_Winter'] + params_df['const'])/
     params_df['const'])











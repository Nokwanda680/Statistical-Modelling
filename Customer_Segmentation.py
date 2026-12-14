import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

#Load the data
df=pd.read_csv('Retailsense_Staging2.csv', dtype={'Invoice': str}, low_memory=False)

df.head(5)

df.Country.value_counts()

df.dtypes

#Convert Quantity to int
df['Quantity']=pd.to_numeric(df['Quantity'],errors='coerce').astype('Int64')
#Convert Price to float(decima)
df['Price']=pd.to_numeric(df['Price'],errors='coerce')

df.tail(5)

#Finding out each RFM Values

#Recency Value
day='2012-01-01'
day=pd.to_datetime(day)
df['Date']=pd.to_datetime(df["Date"])


Recency=df.groupby(["CustomerID"]).agg({"Date": lambda x:((day-x.max()).days)})
Recency.head(3)

#Frequency Value
Frequency=df.drop_duplicates(subset='Invoice').groupby(["CustomerID"])[["Invoice"]].count()
Frequency.head(10)


#Monetary Value
df["total"]=df["Price"]*df["Quantity"]
Money=df.groupby(["CustomerID"])[["total"]].sum()
Money


RFM=pd.concat([Recency,Frequency,Money],axis=1)
RFM

RFM = RFM.rename(columns={
    'Date': 'Recency',
    'Invoice': 'Frequency',
    'total' : 'Monetary'})
RFM

from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
Scaled = scaler.fit_transform(RFM)

from sklearn.cluster import KMeans

inertia = []
for i in np.arange(1,11):
    kmeans = KMeans(n_clusters=i)
    kmeans.fit(Scaled)
    inertia.append(kmeans.inertia_)

plt.plot(inertia,marker='o')

plt.title('Elbow method')
plt.xlabel('Number of clusters')
plt.ylabel('Inertia')

plt.show()

kmeans = KMeans(n_clusters=3)
kmeans.fit(Scaled)
RFM["Clusters"]=kmeans.labels_
RFM

group=RFM.groupby(["Clusters"])[["Recency","Frequency","Monetary"]].mean()
group

def func(row):
    if row["Clusters"]==1:
       return 'Avg.CX'
    elif row["Clusters"]==2:
         return 'whales'
    else:
     return 'Lapsed CX'

    
RFM["Conditions"]=RFM.apply(func,axis=1)
RFM

result=RFM["Conditions"].value_counts()
result

result.plot(kind='barh',color=["Orange","Red","Blue"])
import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('AirPassengers.csv')
df['Month']=pd.to_datetime(df['Month'])
plt.figure(figsize=(8,4))
plt.plot(df['Month'],df['Passengers'])
plt.title('Air Passengers Over Time')
plt.xlabel('Month')
plt.ylabel('Passengers')
plt.tight_layout()
plt.savefig('timeseries_plot.png')
print(df.describe())

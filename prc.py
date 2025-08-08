import pandas as pd
import matplotlib.pyplot as plt
from  sklearn.linear_model import LinearRegression
from  sklearn.model_selection import train_test_split

df=pd.read_csv("residential_energy_usage.csv",parse_dates=["Date"])

df["Days"]=df["Date"].dt.day_name()

plt.figure(figsize=(14,5))
plt.bar(df["Days"],df["Appliance_Usage_kWh"])
plt.show()
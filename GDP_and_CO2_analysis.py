import pandas as pd
df = pd.read_csv('https://github.com/nickeubank/MIDS_Data/raw/refs/heads/master/World_Development_Indicators/wdi_small_tidy_2015.csv')
mortality_rate = df['Mortality rate, infant (per 1,000 live births)']
GDP = df['GDP per capita (constant 2010 US$)']
country = df['Country Name']

import matplotlib.pyplot as plt

plt.scatter(GDP, mortality_rate)

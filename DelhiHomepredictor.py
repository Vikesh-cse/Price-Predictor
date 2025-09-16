import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn import linear_model
df = pd.read_csv("area_price Delhi.csv")
print(df)
plt.plot(df.Area,df.Price , color='black',label = 'Area vs Prices')
plt.legend()
plt.xlabel("Area in sqrt")
plt.ylabel('Prices in Ruppes')
plt.title('The are and there prices')
plt.grid()
plt.show()
reg = linear_model.LinearRegression()
reg.fit(df[['Area']],df.Price)
Area = float(input('Enter the Area (sqft): '))
predict = reg.predict([[Area]])
print('The price is :',predict[0])
 
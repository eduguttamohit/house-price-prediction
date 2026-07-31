from sklearn.linear_model import LinearRegression 
import numpy as np 
houses=np.array([[1],[2],[3]]) 
prices=np.array([102,2096,30443]) 
brain=LinearRegression() 
brain.fit(houses,prices)
a=int(input()) 
new_house=np.array([[a]]) 
priceofnewhouse=brain.predict(new_house) 
print(priceofnewhouse)
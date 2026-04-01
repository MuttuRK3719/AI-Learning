import numpy as np
from sklearn.linear_model import LinearRegression
 
X=np.array([[1],[2],[3],[4],[5]])
y=np.array([30000,40000,50000,60000,70000])
model=LinearRegression()
model.fit(X,y)
prediction=model.predict([[10]])
print(prediction[0])
print(model.score(X,y))

from sklearn.tree import DecisionTreeClassifier

X=np.array([[1],[2],[3],[4]])
y=[0,1,1,1]

model=DecisionTreeClassifier()
model.fit(X,y)
print(model.predict([[2.5]]))

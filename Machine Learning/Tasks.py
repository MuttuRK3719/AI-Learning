# Marks precictor
from sklearn.linear_model import LinearRegression
import numpy as np
# Hrs
X=np.array([[1],[2],[3],[4],[5]])
y=np.array([50,75,95,100,125])
model=LinearRegression()
model.fit(X,y)
prediction=model.predict([[10]])
print(prediction[0])
print(model.score(X,y))

# Salary prediction
exp=np.array([[1],[4],[5],[6],[7],[8],[9],[10]])
salary=np.array([1000,1200,1500,1100,1000,900,800,700])
model2=LinearRegression()
model2.fit(exp,salary)
prediction=model2.predict([[9]])
print(prediction[0])
# print(model2.score(exp,salary))

from sklearn.preprocessing import PolynomialFeatures
poly=PolynomialFeatures(degree=2)
X_poly=poly.fit_transform(exp)
model_curved=LinearRegression()
model_curved.fit(X_poly,salary)
prediction = model_curved.predict(poly.transform([[11]]))
print(f"Curved Prediction for 9: {prediction[0]}")
print("Score for poly model",model_curved.score(X_poly,salary))

# based on Age recomend the products or not
X=np.array([[25,1],[28,0],[30,1],[35,0]])
y=np.array([0,1,0,1])
from sklearn.tree import DecisionTreeClassifier
productSuggessionmodel=DecisionTreeClassifier()
productSuggessionmodel.fit(X,y)
print(productSuggessionmodel.predict([[35,0]]))
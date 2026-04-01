from sklearn.neural_network import MLPClassifier
import numpy as np

X=np.array([[25,30000],[30,50000],[35,70000],[40,90000],[45,110000],[50,130000],[55,150000],[60,170000],[65,190000],[70,210000]])
y=np.array([0,0,1,1,1,1,1,1,1,1])
model=MLPClassifier(hidden_layer_sizes=(1000,),max_iter=1000,random_state=45)
model.fit(X,y)
print(model.predict([[50,1]]),model.score(X,y))
from sklearn.preprocessing import StandardScaler
scaler=StandardScaler()
X_scaled=scaler.fit_transform(X)
model.fit(X_scaled,y)
# print("X scalled",X_scaled)
test=scaler.transform([[5,100]])
print(test)

X=np.array([[2,22],[4,20],[8,16],[12,12],[16,8],[18,6],[22,2],[24,0],[6,6],[8,6],[8,8]])
y=np.array([0,0,1,1,1,1,0,0,1,1,1])
exam_pass_model=MLPClassifier(hidden_layer_sizes=(20,),max_iter=1000,random_state=45)
exam_pass_model.fit(X,y)
print(exam_pass_model.predict([[4,6]]))
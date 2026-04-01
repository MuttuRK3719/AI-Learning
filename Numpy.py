import numpy as np
arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12, ])
reshapedarr=arr.reshape(3,4)
print(reshapedarr)

# question2
columnsSum=reshapedarr.sum(axis=0)
print(columnsSum)
rowSum=reshapedarr.sum(axis=1)
print(rowSum)   

# question3
print(arr[arr%2==0])

# encoding
labels=np.array([0,1,2,1])
print("Encoded",np.eye(3))

arr1=np.array([50,31,100,-11,3,200])
top3=np.partition(arr1,-3)
print(top3)

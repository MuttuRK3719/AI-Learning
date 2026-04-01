import pandas as pd
df=pd.read_csv('/Users/muttanna.r/Downloads/PEHC Automailer for confirmation-Muttanna.r - Raw Data1.csv')
print(df.head())
print(df.shape)
print(df.columns)
cols=["apptdate_date","requestid","age","gender"]
dfSelectedColumn=df[cols]
print(dfSelectedColumn)

print(df[df["age"]>40])

print(df["gender"].value_counts())# just like group by clause
df["age"]=df["age"].fillna(df["age"].mean())
print("Before:", df["age"].isnull())
print(df["age"].isnull().sum())
import os
filePath ="/Users/muttanna.r/Downloads/PEHC Automailer for confirmation-Muttanna.r - Raw Data2.csv"
# if os.path.exists(filePath):
#     os.remove(filePath)
#     print("removed successfully")
# else :
#     print("failed to remove")
df["gender"]=df["gender"].replace({'F':"Female","M":"Male"})
# it check the ranges 0-18 child,18-30 young 
df["age_group"]=pd.cut(df["age"],bins=[0,18,30,40,100],labels=["child","young","adult","senior"])
# df.to_csv("/Users/muttanna.r/Downloads/PEHC Automailer for confirmation-Muttanna.r - Raw Data2.csv",index=False)
print(df.groupby("age").groups)
print(df["providername"].value_counts().head(5))

print(df[df.duplicated("contactno", keep=False)])

fetures=["age","gender"]
print(df[fetures].to_numpy())
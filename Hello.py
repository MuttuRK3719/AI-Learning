import requests
with open("/Users/muttanna.r/Desktop/TextFile.txt", "w") as file:
    file.write("Hii  world\n")
    file.write("second line Hii world ")


fileRead=open ("/Users/muttanna.r/Desktop/TextFile.txt")
content=fileRead.read()
arr =content.split(" ")

fre={}
for st in arr:
    if st in fre:
        fre[st]+=1
    else :
        fre[st]=1

sortedValues=sorted(fre.items(),key=lambda x:-x[1])


for key,val in sortedValues[:5]:
    print(key,val)




url="https://jsonplaceholder.typicode.com/posts/1"
response=requests.get(url)
print(response.status_code)
print(response.json())



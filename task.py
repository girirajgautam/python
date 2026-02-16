tuple=("mango","banana","grapes","kiwi","apple")
print(type(tuple))
input1=input("enter the fruit name to be searched:").lower()
if input1 in tuple:
    print("fruit is available")
else:
    print("fruit is not available")
print("total number of fruits available:",len(tuple))
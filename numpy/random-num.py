from numpy import random
x=random.randint(100) #integer
y=random.rand()  #float
z=random.randint(100,size=(5))
arr=random.randint(100, size=(3,5))
arr1=random.rand(5)
arr2=random.rand(2,3)
arr3=random.choice([1,2,3,7,9])  #select num from choice array
arr4=random.choice([1,2,3,7,9],size=(2,2))
print(arr4)  #select num from choice array with size mention
print(arr3)
print(arr2)
print(arr1)
print(arr)
print(z)
print(x)
print(y)
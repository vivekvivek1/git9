#  Write a Python program to Intersection of two lists 

a = [1,2,3,4,5,6,7,8]  
b = [11,2,43,48,55,6,76,8]
c = []
for i in a:
    for j in b:
        if i == j:
            c.append(i)
print(c)


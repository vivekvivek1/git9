# Write a Python program to check if two given sets have no elements in 
# common

a = {23,45,78,8,56}  
b = {42,55,26,87}  
z = {87,46}
print(a.isdisjoint(b))
print(b.isdisjoint(z))
print(a.isdisjoint(z))

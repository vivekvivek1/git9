# Find the union, symmetric difference, and intersection of the two sets. Print 
# the results of each operation 

set1 = {5, 6, 7, 8, 9, 10, 11, 12, 13, 14}  
set2 = {20, ('Python', 'C'), 10, 11, ('J', 'O', 'E')}

print("Union:", set1.union(set2))
print("Symmetric Difference:", set1.symmetric_difference(set2))
print("Intersection:", set1.intersection(set2))
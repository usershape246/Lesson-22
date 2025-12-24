#Activity 1:
s1 = {1,2,3}
print(s1)

s2 = {1.0, "h3llo", (1, 2, 3)}
print(s2)

s3 = set([1,2,3,6,4])
print(s3)

s4 = set([0,1,3,4,5])
print("Original set:")
print(s4)
s4.pop()
print("The set now:")
print(s4)

#Activity 2:
num_set1 = {68,85,59,20,60,26,60,52}
num_set2 = {32,60,20,93,59,10,16,67}
print("Original sets:")
print(num_set1)
print(num_set2)
print("Intersection of both sets:")
num_set = num_set1.intersection(num_set2)
print(num_set)

import array as arr

array_num = arr.array("i",[1,3,5,3,7,9,3])
print("Original array: ",str(array_num))

print("NUmber of occurances of the number 3 in the said array: ",str(array_num.count(3)))

array_num.reverse()
print("Reverse the order of the items:")
print(str(array_num))
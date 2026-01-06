# Find the maximun element in the array.

arr = [1,3,10,9,2]
max_ele = arr[0]

for i in arr:
    if i > max_ele:
        max_ele = i
    
print("The Maximun element is:", max_ele)
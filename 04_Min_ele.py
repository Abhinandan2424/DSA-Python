# Find the minimum element in the array

arr = [20,32,8,3,98]
min_ele = arr[0]

for i in arr:
    if i < min_ele:
        min_ele = i

print("The minimum element is:", min_ele)
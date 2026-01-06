# search the element in the array.

arr = [20,12,33,54,67,17,97]
target = 10
Found = False

for i in arr:
    if i == target:
        Found = True
        break

if Found:
    print("The element is found")
else:
    print("The element is not found")


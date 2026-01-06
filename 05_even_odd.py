# Count the even and odd 

arr = [20,12,33,54,67,17,97]
even = 0
odd = 0

for i in arr:
    if i % 2 == 0:
        even +=1
    else:
        odd += 1

print("The Even Count is:", even)
print("The Odd Count is:", odd)
# Find the count of frequency 

arr = [1,1,33,4,2,3,4,3,2,5,6]
freq = {}
 
for i in arr:
    if i in freq:
        freq[i] +=1

    else:
        freq[i] = 1

print(freq)

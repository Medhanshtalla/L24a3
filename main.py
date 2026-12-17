L = [4, 5, 1, 2, 9, 7, 10, 8,2266476476,5774857,38475464636,684838271542,57657,]
L2 = ["Medhansh",10,99.8,True]
print(L2)
print("Original List :", L)
  
# variable to store the sum of 
# the list
count = 0
  
# Finding the sum
for i in L:
    count += i
      
# divide the total elements by
# number of elements
avg = count/len(L)
  
print("sum = ", count)
print("average = ", avg)

# Sorting the elements of the list
L.sort()
 
# printing the first element
print("Smallest element is:", L[0])

# printing the last element
print("Largest element is:", L[-1])
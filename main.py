number=[5,6,3,4,8]
even=[x for x in number if x %2==0]
odd=[x for x in number if x %2 !=0]
print(even)
print(odd)

list2=[76,85,47,100,170]
list2.sort()
print(list2)
print("the smallest number is ",list2[0])
print("the largest number is ",list2[-1])

sum=0
for i in list2:
    sum=sum+i

print("the sum of the numbers is ",sum)

numbers_elements=len(list2)
average=sum/numbers_elements

print("the average is ",average)
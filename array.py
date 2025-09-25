 #accessing elements
#import array 
#num=array.array('i',[10,20,30,40])
#print(num[0])
#print(num[2])


#slicing arrays

#import array 
#num=array.array('i',[10,20,30,40])
#print(num[1:4])
#print(num[::-1])


#adding elements
#import array 
#num=array.array('i',[1,2,3])
#num.append(4),

#insert(index,value)
#import array
#nums=array.array('i',[1,2,3,4,])
#nums.insert(5,3)
#print(nums)


#removing elements

#import array
#nums=array.array('i',[1,2,3,4,5])
#nums.remove(1)
#print(nums)


#removing by index number

import array
nums=array.array('i',[1,2,3,4,5])
del nums[3]
print(nums)

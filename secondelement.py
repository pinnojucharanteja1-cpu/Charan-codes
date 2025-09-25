#printing every second element from the beginning 

import array 
nums=array.array('i',[1,2,3,4,5,6])
slice = nums[::2]
print("Every second element",slice)
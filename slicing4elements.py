#slicing the first four elements and their sum

import array
arr=array.array('i',[5,10,15,20,25,30])
slice_arr=arr[:4]

total=0
for num in slice_arr:
 total+=num
 print("first four elements are:",slice_arr)

 print("sum:",total)
                                        
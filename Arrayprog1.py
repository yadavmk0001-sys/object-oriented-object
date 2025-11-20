import array as arr
array_num = arr.array('i', [1, 2, 3, 5, 6, 4, 8])
print("original array: "+str(array_num))
print("No. of accurrences of the number 3 in the said array" +str(array_num.count(3)))
array_num.reverse()
print(str(array_num))
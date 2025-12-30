# learning data scince it's future career that we can use as a career swicher
from time import process_time

# drive google then create new folder and right click to the google colobratory and so on
# also if we need to start lets us use as a python then if we need to create the new cell we can just click the shift +  enter


import numpy as np

import pandas as pd
from thonny.plugins.esp.esp32_api_stubs.urandom import randint



array_1d = np.array([2, 9, 4, 5, 6])
print(array_1d)

array_2d = np.array([[2, 9, 4, 5],
                     [7, 8, 9, 10],
                     [11,12,13,14 ]
                     ])
# print(array_2d)

array_2_frame = pd.DataFrame(array_2d)
print(array_2_frame)




#range array 1 50 and jumps to the 5 digit


random_array1 = np.arange(0,50,5)
print(random_array1)



#random array  in numpy for whole number
random_array2 =  np.random.randint(0,10 , (2,3))
print(random_array2)


# this is used to get the integet number of the random  values
#random randint()





#random array  in numpy for digit  number with 2 rows and 3 columns
random_array3 =  np.random.random((2,3))
print(random_array3)


# so this is used when we need to make the random number to be consistence
# when ever we call that  random number it will return same number
np.random.seed(20)
array_4 = np.random.randint(0,10 , (4,4))
print( "seed unique number random over and over again", array_4)



#find unique number
my_unique = np.unique(array_4)
print("finding the unique number",my_unique)


#finding the first index of the array
first_index = array_4[1]
print( "first index table ",first_index)


#extracting the first two rows from the array

first_two_rows = array_4[:2]
print("first rwo ", first_two_rows)




#find the first two  items index  from the first   two rows
print("firs two items ",random_array2[:2 , :2])



#array that has 3x4 with random numbers 0,10
array_5 = np.random.randint(0,10,(3,4))
print(array_5)



#array that has 3x4 with ones values
array_6 = np.ones((3,4))
print(array_6)



#adding their values array-5 and array_6
my_adding_values = array_5+array_6
print(my_adding_values)  # [[ 6.  8.  6.  3.]  [ 7. 10.  4.  4.]  [10.  1.  7.  3.]]





array_9 = np.random.randint(0,20, (3,3))

array_10 = np.random.randint(0,20, (3,3))
print(" array 9" ,   array_9)
print(array_10)


#multiplying the array9 and array10
multiplying_arrays = array_9*array_10
print(multiplying_arrays)







#mean value of array_10

mean_of_array = np.mean(array_5)
print("mean of array 5 ",array_10)


# square of the array5
square_of_array = np.sqrt(array_5)
print(square_of_array)



print( "more square ", square_of_array **2 )



#max of array
print(array_10.max())
print(array_10.min())





#reshaping the existing array
reshaping_Array_9 = (array_9.reshape(9,1))
print(reshaping_Array_9)

# then we transponse the reshaping_array
print(reshaping_Array_9.T)


#comparing the arrys of 9 and 10
array12 = array_10 > array_9
print(array12)




# the type of the array12
type_of_array = array12.dtype
print(type_of_array)

#is any elemet of array9 equal the element of the array 10
array13 = array_10  == array_9
print(array13)
#type of the comparisions the array
type_of_array1 = array13.dtype
print(type_of_array1)





# we look the element of the array 9 those greathar than the 2

array_9_greathar_2 =  array_9 > 2
print(array_9_greathar_2)



# sorting the element of the array 9

sorting_9 = np.sort(array_9)
print( "sorting the array 9 ",sorting_9)

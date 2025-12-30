import pandas as pd
#series of numebers
numbers = pd.Series([20,40,20,40,50])
print(numbers)

#the mean of the numbers
mean_numner = numbers.mean()
print("mean" , mean_numner)

#average of the numbers
average_number = numbers.sum()
print(average_number)


#series of colors
color = pd.Series(['red' , 'blue' , 'purple'])
print("color" ,  color)


#the series of the cars

cars = pd.Series(['toyoto' , "bugari" , "marcedes"])
print("cars", cars)


# compining the series of the cars and colors



car_taples = pd.DataFrame({'car_header' : cars ,
                           'colors_headers' : color
                           })
print(car_taples)
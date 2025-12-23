#1
#method 1
# user_num = int(input('Enter a number: ')) #2000
# x = int(input('Enter the value of x: '))  #2
# qutient = user_num / x     # 2000 / 2 
# print(qutient)             #2000 / 2 = 1000.0
# qutient_1 = qutient / x    # 1000.0 / 2
# print( qutient_1)          #1000.0/2=500
# qutient_2 = qutient_1 / x  #500 / 2
# print(qutient_2)  #500/2=250
 
#method 2         
# qutient = user_num / x
# print(qutient, end=' ')
# qutient = qutient / x 
# print(qutient, end=' ')
# qutient = qutient / x
# print(qutient)


#2
#(comment)cost = miles/mile per gallon(mpg) * price
# mpg = float(input())
# price = float(input())

# cost_20 = (20/mpg) * price
# cost_70 = (70/mpg) * price
# cost_500 = (500/mpg) * price

# print(f"{cost_20:.2f} {cost_70:.2f} {cost_500:.2f}") #for float formatting to 2 decimal places

#3 half life of caffeine is 6 hours
# caffine_mg = float(input())

#After 6 hours
# after_6hrs = caffine_mg * (1/2) #100 * (1/2) = 50
# after_12hrs = after_6hrs * (1/2) #50 * (1/2) = 25
# after_24hrs = after_12hrs * (1/2) #25 * (1/2) = 12.5

# print(f"{after_6hrs:.2f} {after_12hrs:.2f} {after_24hrs:.2f}")


#4
#Calories = ( (Age x 0.2757) + (Weight x 0.03295) + (Heart_Rate x 1.0781) — 75.4991 ) x Time / 8.368

# age = float(input("Enter your age: "))
# weight = float(input("Enter your weight: "))
# heart_rate = float(input("Enter your heart rate: "))
# time = float(input("Enter time of exercise(in minutes): "))

# calories = ((age * 0.2757) + (weight * 0.03295) + (heart_rate * 1.0781) -75.4991) * time / 8.368

# print(f"calories are {calories:.2f}")

#5
# x = float(input("Enter value of x: "))
# y = float(input("Enter value of y: "))
# z = float(input("Enter value of z: "))

# # x to the power z
# val_1 = x ** z   #x is raised to the power z

# # x to the power y and y to the power z
# val_2 = x ** (y**z)

# val_3 = abs(x - y)  #we write abs because absolute value is always positive(we dont want negative values)

# #square root of val_1 i.e x ** z
# val_4 = (val_1) ** 0.5

# print(f"{val_1:.2f} {val_2:.2f} {val_3:.2f} {val_4:.2f}")

#6 piano key frequency

# fn = f0 * r * n where r = 2**(1/12)
# #f0 = 440 n is the distance(num of keys) from f0

# f0 = float(input("Enter frequency of first key: "))  #f0

# r = 2 ** (1/2) 
# for n in range(4):  #0,1,2,3 keys
#  fn = f0 * (r ** n)
#  print(f"{fn:.2f}Hz")

# 7
#basic revision

# num_1 = int(input("Enter a integer(32 - 126): \n"))
# float_1 = float(input("Enter a float value: \n "))
# char_1 = (input("Enter a charecter: \n"))
# str_1 = input("Enter a string:/n ")


# 8 1)
# lemonade ingredients - yields 
# 0.5 cup(s) lemon juice
# 1.00 cup(s) water
# 0.25 cup(s) agave nectar
# above data is for 1 cup


#lemonade recipex
# lemon_juice = input('Amount of lemon juice(cups):  ')
# water = input('Amount of water required9(cups): ')
# agave_nectar = input('Amount of agave nectar required(cups): ')
# serving = int(input('How many servings does this make: '))


#8 2)
# servings = input(f'Enter total servings(glass): ')
# lemon_juice = 0.50 * float(servings)
# water = 1.00 * float(servings)
# agave_nectar = 0.25 * float(servings)
# print(f'Lemon juice: {lemon_juice:.2f}')
# print(f'Water: {water:.2f}')
# print(f'Agave nectar: {agave_nectar:.2f}')

# 8 3) cups to gallon
# 1 cup = 16 gallon
# gallons = cup / 16
# servings = input(f'Enter total servings(glass): ')
# lemon_juice = 0.50 * float(servings)  
# water = 1.00 * float(servings)    
# agave_nectar = 0.25 * float(servings) 
# print(f'Lemon juice: {lemon_juice:.2f} ')
# print(f'Water: {water:.2f} ')
# print(f'Agave nectar: {agave_nectar:.2f} ')
# print()
# print()
#  #In gallons
# print('Values in gallons: ')
# lemon_juice = lemon_juice / 16
# print(f'lemon juice in gallons: {lemon_juice:.2f}')
# water = water / 16
# print(f'water in gallons: {water:.2f}')
# agave_nectar = agave_nectar / 16
# print(f'agave nectar in gallons: {agave_nectar:.2f}')


# 9 1), 2), 3)
# food_item_1 = input('Enter food item name: ')
# quantity_1 = input('Enter the quantity of first food item: ')
# price_1 = 50 * float(quantity_1)
# print(price_1,"$")
# print()
# food_item_2 = input('Enter food item name: ')
# quantity_2 = input('Enter quantity of second food item: ')
# price_2 = 40 * float(quantity_2)
# print(price_2,"$")
# print()
# print()
# print('RECEIPT: ')
# print(food_item_1, "x", quantity_1 )
# food_item_1 = float(price_1) * float(quantity_1)
# print(price_1,"$")
# print()
# print(food_item_2, "x", quantity_2 )
# food_item_2 = float(price_2) * float(quantity_2)
# print(price_2,"$")

# total = price_1 + price_2
# print()
# print(f'Total cost is: {total:.2f}')
# granuity = 3.00
# total = total + granuity
# print()
# print(f'Total cost with 15% granuity is: {total:.2f}')











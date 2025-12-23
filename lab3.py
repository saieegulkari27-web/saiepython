# #1 input formatted output
# caffeine_mg = float(input("Enter amount of caffine in mg: "))
# # 3 lifecycles of caffine
# hours = int(input('Enter number of hours: '))  #i/p = 6

# hour_1 = caffeine_mg  #hr_1 = 100
# hours1 = hours * 2    #hr1=(6*2=12)
# hour_2 = hour_1 / 2   #hr_2(6*2=12) = 50 (100/2)
# hours2 = hours1 * 2   #hr2=(12*2=24)
# hour_3 = hour_2 / 2   #hr1=(6*2=12) = 25 (25/2)

# print(f'At {hours:.2f} hours, caffine is {caffeine_mg:.2f}')  #6 = 100
# print(f'At {hours1:.2f} hours, caffine is {hour_2:.2f}')
# print(f'At {hours2:.2f} hours, caffine is {hour_3:.2f}')


#2
# phone_number = int(input('Enter your phone number: '))
# phone_number1 = phone_number % 100000  ## gives numbers from right to left
# print(phone_number1)
# phone_number2 = phone_number // 10  ## gives numbers right to left after mentioned 0s
# print(phone_number)

#3
# current_price = int(input('Enter the current price: '))
# last_month_price = int(input('Enter last months price: '))
# change_in_price = current_price - last_month_price
# print(f'Change in price is of Rs {change_in_price:.2f}. ')
# mortgage = (current_price * 0.051)/12
# print(f'Mortgage is of Rs {mortgage:.2f}.')


#4
# num_1 = float(input('Enter a number: '))
# num_2 = float(input('Enter a number: '))
# num_3 = float(input('Enter a number: '))
# num_4 = float(input('Enter a number: '))

# product = num_1 * num_2 * num_3 * num_4
# average = (num_1 + num_2 + num_3 + num_4)/4

# print(f'{product:.0f} {average:.0f}')
# print(f'{product:.2f} {average:.2f}')

#5

# str_1 = input('Enter a word: ')
# str_2 = input('Enter a word: ')
# str_3 = input('Enter a number: ')
# #5(1)
# print('You entered:',end=' ')
# print(str_1,end=' ')
# print(str_2,end=' ')
# print(str_3,)  
# #5(2)
# First_Password = f'{str_1}_{str_2}'
# Second_password = f'{str_3}{str_1}{str_3}'
# print('First password:',First_Password)
# print('Second password:',Second_password)                  
# #5(3)
# print(f'Number of characters in {First_Password}: {len(First_Password)}')
# print(f'Number of characters in {Second_password}: {len(Second_password)}')



#6
# Wall area: 180 square feet
# Paint needed: 0.51 gallons
# Cans needed: 1 can(s)

#*******6(1)
# height = int(input('Enter height of the wall:\n'))
# width = int(input('Enter width of the wall:\n'))
# wall_area = height * width
# print(f'Wall area: {wall_area} sq feet')
# # 1 gallon covers 350sq feet
# #6(2)
# paint = (wall_area/350)
# print(f'Paint needed:{paint:.2f} gallons')
# cans_needed = int(paint + 0.9999)
# print(f"Cans needed: {cans_needed} can(s)")
# print('Choose a color to paint the wall:\n')
# color = input()
# dict = {'red':35,
#         'blue':25,
#         'green':23
#         }


# cost = dict[color]
# cost_per_can = dict[color]
# total_cost = cans_needed * cost

# print(f'Cost of purchasing {color} paint:{total_cost}$')


#7
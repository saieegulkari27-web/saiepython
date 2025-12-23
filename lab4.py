#1)
# values or rgb
# red = int(input('Enter a number: '))         ####wrong
# green = int(input('Enter a number: '))
# blue = int(input('Enter a number: '))

# # #finding minimum value 
# min_value = red   ## min_value = 130
# if green < min_value:   ## 50 < 130 true
#     min_value = green  ## therefore min_value = 50
#     print(f'Minimum Value is: {min_value}')

# if blue < min_value:   # 130 < 50(minimum value)
#     min_value = blue   # therefore false  min val != blue
#     print(f'Minimum Value is: {min_value}')

#     #removing gray from all colors
# red = red - min_value
# green = green - min_value
# blue = blue - min_value

# print('Therefore after removing gray from all colors we get')
# print(f'red:{red}')
# print(f'green:{green}')
# print(f'blue:{blue}')


#2)
# a = int(input('Enter value of a: '))
# b = int(input('Enter value of b: '))
# c = int(input('Enter value of c: '))
#finding minimum number

# min_num = a      #5 = min_num
# if b < min_num:  # 1 < 5 >>> true
#     min_num = b  # min_num = 1
#     print(f'Minimum value is {min_num}') #min val = 1

# if c < min_num:  # 4 < 1 >>>>> false
#     min_num = c  # false
#     print(f'Minimum value is {min_num}') #min val = 1
# print(f'Minimum value is {min_num}')

##nested if

# if a > b:
#     if a > c:
#         print('a is greatest among all')
#     else:
#         print('c is greatest among all')
# elif b > c:
#     print('b is greatest among all')
# else:
#     print('c is greatest among all')


#3)
# high_way = int(input('Enter a number: '))

# if high_way >= 1 and high_way <= 99:
#     print("It's a primary highway")
#     if high_way % 2 == 0:
#          print('Runs north/south')
#     else:                           
#          print('Runs east/west')        
# elif high_way >= 100 and high_way <= 999:
#      x = high_way % 100
#      if x == 0:
#           print('Invalid 00 not found')
#      else:
#           if x % 2 == 1:
#                print("It's auxiliary highway")
#                print('Runs north/south')
#           else:
#                print("It's auxiliary highway")
#                print('Runs east/west')                          
# else:
#      print('Entered number is invalid')


#4)
### The dates for each season in the northern hemisphere are:
###Spring: March 20 - June 20     #march
###Summer: June 21 - September 21
###Autumn: September 22 - December 20
###Winter: December 21 - March 19

# month = input('Enter a month: ')
# date = int(input('Enter the date: '))

# if date < 1 or date > 31:
#     print('Entered date is invalid')
# elif month == 'march':
#     if date < 20:
#         print('It\'s Spring')
#     else:
#         print('It\'s Winter')
# elif month == 'april' or month == 'may':
#     print('It\'s Spring')
# elif month == 'june':
#     if date < 20:
#         print('It\'s Spring')
#     else:
#         print('It\'s Summer')
# elif month == 'july' or month == 'august':
#     print("It's Summer")
# elif month == 'september':
#     if date < 21:
#         print("It's Summer")
#     else:
#         print("It's Autumn")
# elif month == 'october' or month == 'november':
#     print("It's Autumn")
# elif month == 'december':
#     if date < 20:
#         print("It's Autumn")
#     else:
#         print("It's Winter")

# elif month == 'january' or month == 'february':
#         print("It's Winter")
# else:
#         print('Invalid entery')


#5



#7
# Oil change -- $35
# Tire rotation -- $19
# Car wash -- $7 


# service = input('Enter the desired auto service: ')
# print(f'You entered: {service}')

# if service == 'Oil Change':
#     print(f'Cost of {service} is $35')
# elif service == 'Tire Rotation':
#     print(f'Cost of {service} is $19')
# elif service == 'Car Wash':
#     print(f'Cost of {service} is $7')
# else:
#     print('Sorry, service not available')


#8

# dict = {'Oil change':35,
#         'Tire rotation':19,
#         'Car wash':7,
#         'Car wax':12,
#         'No service':00
#         }


# print("Davy's auto shop services")
# print("Oil change -- $35")
# print("Tire rotation -- $19")
# print("Car wash -- $7")
# print("Car wax -- $12")

# service_1 = input('Enter the first desired service: ')
# service_2 = input('Enter the second desired service: ')

# if service_1 == 'Oil change':
#     print(f'{service_1} is of $35')
# elif service_1 == 'Tire rotation':
#     print(f'{service_1} is of $19')
# elif service_1 == 'Car wash':
#     print(f'{service_1} is of $7')
# elif service_1 == 'Car wax':
#     print(f'{service_1} is of $12')

# if service_2 == 'Oil change':
#     print(f'{service_2} is of $35')
# elif service_2 == 'Tire rotation':
#     print(f'{service_2} is of $19')
# elif service_2 == 'Car wash':
#     print(f'{service_2} is of $7')
# elif service_2 == 'Car wax':
#     print(f'{service_2} is of $12')
# elif service_2 == '-':
#     print('No Service')

# print(f'{"Davy\'s auto shop services":^30}')
# print(f'{"INVOICE":^30}')
# print(f'{service_1}.......{dict[service_1]}')
# print(f'{service_2}.......{dict[service_2]}')
# total_amt = dict[service_1] + dict[service_2]
# print(f'Total:{total_amt}')


#9
# par(3,4 or 5)+ stroke 
    # par = int(input('Enter the par 1: '))
    # stroke = int(input('Enter the stroke 2: '))


    # if par == 3 and stroke == 3:
    #     print('Eagle')
    # elif (par == 3 and stroke == 4) or (par == 4 and stroke == 3):
    #     print('Birdie')
    # elif (par == 3 and stroke == 5) or (par == 4 and stroke == 4) or (par == 5 and stroke == 3):
    #     print('Par')
    # elif (par == 4 and stroke == 5) or (par == 5 and stroke == 4):
    #     print('Bogey')
    # else:
    #     print("Error")

#9(second method✅)

# par = int(input('Enter the par: '))
# stroke = int(input('Enter the number of stroke: '))

# if par not in (3,4,5):
#     print('Error')
# else:
#     diff = stroke - par
#     if diff == -2:
#         print('Eagle')
#     elif diff == -1:
#         print('Birdie')
#     elif diff == 0:
#         print('Par')
#     elif diff == 1:
#         print('Boegy')
#     else:
#         print('Something went wrong')
        










                               


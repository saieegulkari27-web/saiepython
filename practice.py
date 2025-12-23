#2.4 Numeric type: floating-point

# miles = float(input("Enter value in miles: "))
# hrs_to_fly = miles / 500  #assuming speed of aeroplane is 500 miles/hr
# hrs_to_drive = miles / 60  #assuming speed of car is 60 miles/hr

# print("Total ", miles, "miles")
# print("Time take by aeroplane is: ", hrs_to_fly)
# print("Time taken by car is: ", hrs_to_drive)

# 2.6 Python expression

# down_payment = int(input("Enter the amount of down payment: "))
# payment_per_month = int(input("Enter the amount of payment per month: "))
# no_of_months = int(input("Entr number of months: "))

# total_cost = down_payment + (payment_per_month * no_of_months)
# print("Total cost is:", total_cost)

# 2.7 Practice home

#prefix

# phone_num = 9365471212
# tmp_val = phone_num % 10000  #9365471212 => 1212
# print(tmp_val)
# tmp_val_1 = phone_num // 100  #9365471212 => 93654712
# print(tmp_val_1)

# tmp_val_2 = tmp_val_1 // 10000 #93654712 => 9365
# print(tmp_val_2)



# *Data types in python*

# gorge_v = "His majesty king gorge V is the king of great britain."\
#               "He is the ruler of British emperor."\
#                 "With the grace of god, he is the most powerful ruler in the world."\
#                     "He rules Britaian, India, Ireland and many other countries."

# gandhi = "Mohandas karamchand gandhi."

# jhon_f_kennedy = 'JFK'

# *len function*
# print(len(gorge_v), "Characters in gorge_v are very long.")
# print(len(gandhi), "Characters in gandhi are better.")
# print(len(jhon_f_kennedy), "Characters in jhon_f_kennedy are very short.")

#Accessing characters using indexing

# print(jhon_f_kennedy[2])   #we can access any number of index from the string
# print(gandhi[7])
# print(gandhi[8])

#changing case 
# jhon_f_kennedy = 'jfk'
# jhon_f_kennedy_lower = jhon_f_kennedy
# print(jhon_f_kennedy_lower)

                         #OR

# # print(jhon_f_kennedy.lower())  #lower case
# print(jhon_f_kennedy.upper()) #upper case

# Concatenation of strings
# term_1 = '123'
# term_2 = 'abc'
# term_3 = '456'
# term_4 = term_1 + term_2 + term_3  #we cannot concatenate string with integer directly
# print(term_4)


#note: concatenation is only possible with same data types

# Operations in list

# list_1 = [2,2.90,3.1,2,1,3,1]
# list_2 = [5,6,7,3.2,7,6,5]

# len()
# print(len(list_1))
# print(len(list_2))

# concatenation
# list_3 = list_1 + list_2
# print(list_3)

# min(), max(), sum(), index(), count()
# print(min(list_1))
# print(min(list_2))
# print(min(list_3))
# print(max(list_3))
# print(sum(list_1))
# print(sum(list_2))
# print(sum(list_3))
# print(list_2.index(7))
# print(list_3.count(7))


# list methods: append, pop, remove, sort, reverse

# student_name = ['Sia', 'Ria', 'Maya', 'Tia', 'Tia', 'Sia', 'Lia', 'Sia']
# print(student_name)
# #repeatition of elements or occurence of elements
# print(student_name.count('Sia'))
# #len()
# print(len(student_name))
# #accessing using index
# print(student_name[-1]) #last element
# # accesing index number using its value
# print(student_name.index('Maya'))
# #append(add at last)
# student_name.append('Nia')
# print(student_name)
# #pop(remove element using index number)
# student_name.pop(-2)
# print(student_name)
# #remove (removes elment using its value )
# student_name.remove('Sia')
# print(student_name)
# #Update using index
# student_name[1] = 'Dia'
# print(student_name)

#EXAMPLE 2:

# list_1 =['cabbage', 'tomato', 'carrot', 'potato']
# list_2 = ['apple', 'banana', 'grapes','mango']

# #CONCATENATION
# list_3 = list_1 + list_2
# print(list_3)

# #LEN()
# print(len(list_3))

# #INDEX NO.
# print(list_3[1])
# print(list_3.index('tomato'))

# #UPDATING LIST
# list_3[1] = 'Brinjal'
# print(list_3)

# #COUNT
# print(list_3.count('Brinjal'))

# #APPEND
# list_3.append('tomato')
# print(list_3)

# #POP = index no.
# list_3.pop(-2)
# print(list_3)

# #remove
# list_3.remove('carrot')
# print(list_3)




# TUPLE

# tuple_1 = (3,4,5,6,1,2,7,8,2,1,2)

# print(tuple_1)
# print(min(tuple_1))
# print(max(tuple_1))
# print(tuple_1.index(5))
# print(tuple_1.count(2))


# name_1 = ('sara', 'ria', 'sia', 'saie', 'pia', 'sia')

# print(name_1)
# print(len(name_1))
# print(name_1.index('sia'))     #to get the index number of certain value
# print(name_1[2])               #to get the value of certain index number
# print(name_1.count('sia'))     #Occurance


#SET

# num_1 = {1,2,3,4,3,2,1,5,7,6}  #the repeating number will be printed only once
# num_2 = {5,6,7,8,7,6,5,1,2}
# print(num_1)
# print(num_2)

# num_1.add(9)
# print(num_1)

# num_2.add(3)
# print(num_2)

# num_1.remove(9)
# print(num_1)

# num_2.pop()
# print(num_2)

# print(num_1.union(num_2))
# print(num_1.intersection(num_2))
# print(num_1.difference(num_2))



# my_set = {1, 2, 3}
# my_list = [4, 5, 6]
# my_set.update(my_list)
# print(my_set)

#set function arranges elements randomly so there is no index num
# name_1 = {'Saie', 'sia', 'seema', 'sara'}
# name_2 = {'nia', 'neha', 'nina'}
# print(name_1)
# print(name_2)
# print(len(name_1))
# print(len(name_2))
# result_set = name_2.union(name_1)
# print(result_set)


# result_set.add('ria')
# print(result_set)
# result_set.remove('Saie')
# print(result_set)
# result_set.pop()
# print(result_set)


# print(result_set.intersection(name_2))
# print(result_set.difference(name_2))



# DICTIONARY

# fruit_1 = {
#               'apple':20,
#               'banana':30,
#               'mango': 40,
#               'grapes':50
              
#           }  


# print(fruit_1)
# print(len(fruit_1))

# fruit_1['apple'] = 70
# print(fruit_1)
# fruit_1['kiwi'] = 45
# print(fruit_1)
# del fruit_1['grapes']
# print(fruit_1)
# print(fruit_1['apple'])  #accessing value of a element using its key


# if-elif-else

# discount for 60+

# Hotel_rate = 150
# user_age = int(input('Enter your age: '))
# if user_age > 60:
#     Hotel_rate = Hotel_rate - 20
#     print('Congrats you unlocked a discount, your bill is of', Hotel_rate, 'dollars')
# else:
#     print('Your bill is of', Hotel_rate, 'dollars')


#party packages for anniversary

# years_of_marriage = int(input('Enter the number of years you have been married: '))
# party_package = 330
# if years_of_marriage == 10:
#     print('Congrats its a decade')
#     party_package = party_package - 20
#     print('You unlocked a discount on you package')
#     print('Your bill is of', party_package, 'dollars')
# elif years_of_marriage == 25:
#     print('Congrats its a silver jubilee')
#     party_package = party_package - 30
#     print('You unlocked a discount on your package')
#     print('Your bill is of', party_package, 'dollars')
# elif years_of_marriage == 50:
#     print('Congrats its a golden jubilee')
#     party_package = party_package - 40
#     print('You unlocked a discount on your package')
#     print('Your bill is of', party_package, 'dollars')
# else:
#     print('Congrats on your anniversary')
#     party_package = party_package - 5
#     print('You unlocked a discount on your package')
#     print('Your bill is of', party_package, 'dollars')


#positive or negative number
# num_1 = int(input('Enter a number: '))
# if num_1 > 0:
#     print('The entered number is positive.')
# else:
#     print('The entered number is negative.')

# even & odd

# num_1 = int(input('Enter a number: '))
# if num_1 == 0:
#     print('Not applicable')
# elif  num_1 % 2 == 0:
#     print('The entered number is a even number')
# else:
#     print('The entered number is a Odd number')


#relational operators

# user_age = int(input('Enter your age: '))
# if user_age <= 16:     #age 0-16
#     print("Your insurace price is RS 1,000")
# elif user_age <= 25:
#     print("Your insurance price is RS 2,000")
# elif user_age <= 45:
#     print("Your insurance price is RS 5,000")
# else:
#     print("Your insurance price is RS 10,000")
   


# And gate
# I1 = int(input('Enter input 1: '))
# I2 = int(input('Enter input 2: '))

# if ((I1 == 0) and (I2 == 0)):
#     print('Y = 0')
# elif ((I1 == 0) and (I2 == 1)):
#     print('Y = 0')
# elif((I1 == 1) and (I2 == 0)):
#     print('Y = 0')
# elif ((I1 == 1) and (I2 == 1)):
#     print('Y = 1')
# else:
#     print('Invalid condition')


#if else
# a = int(input('Enter value of a: '))
# b = int(input('Enter value of b: '))
# c = int(input('Enter value of c: '))

# if a > b:
#     if a > c:
#         print('a is greatest among all 3')
#     else:
#         print('c is greatest among all 3')
# elif b > c:
#     print('b is greatest among all 3 ')
# else:
#     print('c is greatest among all 3')


#If-Else
##if
# age = int(input('Enter your age: '))
# hotel_rate = 155

# if age > 65:
#     hotel_rate -= 20
   
# print(f'Your bill is of ${hotel_rate}')

##4.1 if else

# user_age = int(input('Enter the age of user: '))
# if user_age < 25:
#     print(f'Price of insurance is 4800')

# else:
#     print(f'Price of insurance is 2200')

##if-elif-else
# num_years = int(input('Enter the number of years of marriage: '))
# if num_years == 1:
#     print('Congrats!\nNewly Weds...')
# elif num_years == 10:
#     print('Congrats!\nA decade...')
# elif num_years == 25:
#     print('Congrats!\nIt\'s a silver jubliee...')
# elif num_years == 50:
#     print('Congrats!\nIt\'s a golden jubliee...')
# else:
#     print('Congrats on your anniversary...') 

## 4.2
## even odd
# user_num = int(input('Enter a number: '))
# if user_num % 2 == 0:
#     print(f'{user_num} is a even number')
# else:
#     print(f'{user_num} is a odd number')

## positive negative
# user_num = int(input('Enter a number: '))
# if user_num > 0:
#     print(f'The entered number {user_num} is a positive number. ')
# elif user_num < 0:
#     print(f'The entered number {user_num} is a negative number. ')
# else:
#     print('The entered number is invalid')


##4.3 & 4.4
# user_age = int(input('Enter your age: '))
# if user_age < 10:
#     print('Not eligible')
# elif user_age < 20:
#     print('Under 20')
# elif user_age < 30:
#     print('Under 30')
# else:
#     print('Not eligible')

# phone_num = 9365551212
# tmp_val = phone_num // 10000
# print(tmp_val)
# tmp_val_1 = phone_num % 100
# print(tmp_val_1)

#Section 5 Loop

#Eg:
# l_1 = [-9,23,45,-21,26,3,62,-90]
# counter = 0
# i = 0

# for i in l_1:
#     if i < 0:
#         counter += 1
# print('counter:',counter)

# 5.2
# curr_power = 2
# user_char = input('Enter either "y" or "n": ')

# while user_char == 'y':
#     print(curr_power)
#     curr_power = curr_power * 2
#     user_char = input('Enter either "y" or "n": ')
# print('Done✅')

# Eg:2
# nose = '0'
# user_input = '='

# while user_input != 'q':
#     print(f'      {user_input}  {user_input}  ')
#     print(f'         {nose}')
#     print(f'       {user_input*5}         ')
#     print()

#     user_input = input("Enter a character ('q' for quit):\n" )
#     user_val = user_input[0]
# print('Goodbye!\n')

# num = int(input('Enter a number: '))

# while num > 0:  ## 902  
#     print(num % 10)  ## 902 % 10 = 90.2 
#     num = num // 10  ## 90.2// =   #ask chat gpt for review/

##factorial of n

# n = int(input('Enter a number: '))  #n = 5
# result = 1  #result should be 1 because if its 0 the result will be 0(*in this case)
# i = 1  #we can not keep i as zero because are result will be then always 0

# while i <= n:    #condition when n=5 1<2<3<4<=5
#     result = result * i
#     i += 1
# print(f'Factorial of {n} is {result}')


# n = int(input("Enter a number: "))
# result = 1
# i = 1
# while i <= n:
#     result = result * i
#     i += 1
# print(f'Fantorial of {n} is {result}')


#average 
# total = 0
# counter = 0

# user_num = int(input('Enter a number: '))

# while user_num > 0:
#     total = total + user_num
#     counter += 1
#     user_num = int(input('Enter a number: '))
# print(f'Average = {(total/counter):.0f}')


#factorial of n
# n = int(input('Enter a number: '))
# result = 1
# i = 1

# while i <= n:
#     result = result * i
#     i += 1
# print(f'Factorial of {n} is {result}')


# #average
# num = int(input('Enter a number: '))
# total = 0
# counter = 0 

# while num > 0:
#     total +=num
#     counter += 1
#     num = int(input('Enter a number: '))
# print(f'Average is {(total/counter):.0f}')

#even odd

# n = int(input('Enter a number: '))
# i = 0

# while n % 2 == 0:
#     print('Even number')
#     n = int(input('Enter a number: '))
# print('The entered number is a odd number')



# positive negative
# num = int(input('enter a number: '))

# while num != 0:
#     if num > 0 :
#         print('Its a positive num')
#     else:
#         num < 0 
#         print('Its a negative number')
#     num = int(input('Enter a number: '))
# print('Number is not valid')


#while loop with senitinel value

# num = int(input('Enter a number: '))
# total = 0
# counter = 0

# while num > 0:
#     total += num
#     counter += 1
#     num = int(input('Enter a number: '))
# print(f'Average is {(total/counter):.0f}')


#incrementing while loop
# num = int(input('Enter a number: '))
# i = 1

# while i <= num:
#     print(i)
#     i += 1


#table of 2
# num = int(input('Enter a number: '))
# counter = 1
# mul = 1

# while counter <= 10:
#     mul = num * counter
#     print(f'{num} x {counter} = {mul}')
#     counter = counter + 1


# num = int(input('Enter a number: '))
# counter = 1
# mul = 1

# while counter <= 10:
#     mul = num * counter
#     print(f'{num} x {counter} = {mul}')
#     counter = counter + 1



# num = int(input('Enter a number: '))
# counter = 1

# while counter <= 10:
#     mul = num * counter
#     print(f'{num:<3}  {'x':^2} {counter:<5}  {'='}  {mul:<40}')
#     counter = counter + 1



#for loop basics

# for name in ["Saie","Satyajeet","Abhi"]:
#     print(f'Hi! {name}')

#tv channels

channels = {'MTV': 200,
            'CNBC': 201,
            'FOX':202,
            'NBC':203,
           }  
for c in reversed(channels):
    print(f'{c} is on channel no. {channels[c]}')
# for c in channels:
#     print(f'{c} is on channel no. {channels[c]}')


#str
# my_str = ''
# for c in 'Take me to the moon':
#     my_str += c + '_'
# print(my_str)


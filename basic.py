
# str_1 = 'hi'
# str_2 = 'saie'
# print(str_1  +  str_2)

#02/12/25
#list basics

#in python list(array in other languages) can have different data types unlike other programming languages
# student_name = ['Saie', 'Divya', 'Swapnil']
# print(len(student_name))
# print(student_name[0]) 
# print(student_name[2])
# print(student_name[-2])
# print(student_name)

#Update list
# student_name[2] = 'Paras'
# print(student_name)

# my_nums = [1,20,10]
# my_nums[1] = -28
# print(my_nums)

#append to add at end
# student_name.append('Paras')
# print(student_name)

#pop is used to remove last element through it we pass the index num
# student_name.pop(1)
# print(student_name)

# #remove: in this we need to pass the value and it remove's the last value
# student_name.remove('Saie')
# print(student_name)
#if there are two same value 'first value' will be removed

#function in list

# fruit_name = ['mango', 'banana', 'apple', 'chikoo']
# vegiee_name = ['potato', 'cabbage', 'capsicum','carrot']
# print(vegiee_name.index('carrot'))
# new_list = fruit_name + vegiee_name
# print(new_list)

# num_list = [2,5,6,8,3,2,7,8,7]
# print(min(num_list))   #returns minimum value from the list
# print(max(num_list))   #returns maximum value from the list
# print(sum(num_list))   #returns sum of all values in the list
# print(num_list.index(7))      #returns index of first occurence 
# print(num_list.count(7))     #returns how many times the value occured

#tuple basics
# marks = (90, 23 , 45, 89, 92)
# print(marks)
# print(len(marks))
# print(min(marks))
# print(max(marks))
# print(marks.index(89))
# print(marks.count(45))

#in tupple we cannot update it, like pop, remove, append
#its used for fixed elements which does not require mutation


# food_items = ['burger', 'soup', 'noodles', 'rice',]
# print(food_items)
# print(len(food_items))
# food_items.append('curry')
# print(food_items)
# food_items.pop(0)
# print(food_items)
# food_items.remove('noodles')
# print(food_items)


#03/12/25

#Sets: these are the unordered collection of unique items

# nums1 = set([1,2,3,5,6,8]) #we can pass list, tuple or string to set
# nums2 = set([7,6,5])
# print(nums1)
# print(nums2)

# student_name = {'Anay', 'sujay', 'swami', 'manish'}  #set declaration using {}
# print(student_name)
#set does not have index so we cannot access elements using index

# student_name.add('Saie')
# print(student_name)
# student_name.remove('sujay')  # to remove specific element we pass value
# print(student_name)
# student_name.pop()    #in pop we dont pass anything it removes random element
# print(student_name)
# student_name.clear()   #in clear it removes all elements and returns set()
# print(student_name)  

# set_1 = {1,2,3,4,5}
# set_2 = {4,5,6,7,8,2}
# # set_1.update(set_2)   #it adds all elements of set_2 to set_1
# # print(set_1)    

# set_2.update(set_1)  # to update
# print(set_2)

# Set union
# set_1 = {'saie', 'sia', 'sara'}
# set_2 = {'priya', 'pari', 'priyanka'}
# set_3 = {'anna', 'alia', 'arya'}
# set_4 = {'mira', 'maya', 'manda'}

# result_set = set_1.union(set_2, set_3)
# result_set2 = set_1.union(set_2)
# print('Union of set_1 and set_2 is:', result_set2)  
# print('Union of set_1, set_2 and set_3 is:', result_set)   #random union in set()

# #intersection in set
# result_set = result_set.intersection







#dictionary basics

# fruits = { 
#             'mango' : 12,
#             'apple' : 60,
#             'banana' : 25,
#             'grapes' : 40,
  
#          } 

# print(fruits)
# print(fruits['apple']) #accessing value using key

# fruits['Kiwi'] = 80 #adding new key value pair
# print(fruits)

# fruits['banana'] = 30 #updating value of existing key
# print(fruits)

# del fruits['grapes'] #deleting key value pair using key
# print(fruits)

#----------------------------------------------------------------------
#if else
# hotel_rate = 155
# user_age  = int(input("Enter your age: "))
# if user_age > 65:
#     hotel_rate = hotel_rate - 20
# else:
#     print(f'hotel rate is {hotel_rate}')   

#positive negative number
# num = int(input('Enter a number: '))
# if num > 0:
#     print(f'{num} is a positive number')
# else:
#     print(f'{num} is a negative number')








#anniversary

# num_years = int(input('Enter numbers of years of marriage: '))
# if num_years == 1:
#     print('Newly Weds')
# elif num_years == 25:
#     print('silver jubilee')
# elif num_years == 50:
#     print('golden jubilee')
# else:
#     print('Happy Anniversary')
    

#hotel_rate discount
#  equality operator
   # == is equal to
   # != is not equal to

# hotel_rate = 155
# num_years = int(input("Enter number of years of marriage: "))
# if num_years == 50:
#     hotel_rate = hotel_rate / 2
#     print('Congratulations on your marriage anniversary!')
#     print(f'Your hotel rate after discount is: {hotel_rate}')
# else:
#     print(f'Your hotel rate is: {hotel_rate}')

#even odd number
# num = int(input('Enter a number: '))
# if num % 2 == 0:
#     print(f'{num} is a even number')
# else:
#     print(f'{num} is a odd number')


#08/12/25

#And, or, not operator

# sub1 = int(input('Enter marks of subject 1: '))
# sub2 = int(input('Enter marks of subject 2: '))
# sub3 = int(input('Enter marks of subject 3: '))

# total = sub1 + sub2 + sub3
# per = total / 3

# if per >= 90:
#     print('Merit')
#     print(f'Percentage are: {per:.2f}')
# elif per >= 75 and per < 90:
#     print(f'Distinction')
#     print(f'Percentage are: {per:.2f}')
# elif per >= 60 and per < 75:
#     print('First class')
#     print(f'Percentage are: {per:.2f}') 
# elif per >= 45 and per < 60:
#     print('Second class')
#     print(f'Percentage are: {per:.2f}')
# elif per >= 35 and per < 45:
#     print('Third class')
#     print(f'Percentage are: {per:.2f}')
# else:
#     print('Fail')
#     print(f'Percentage are {per:.2f}')    



# Office_num = int(input('Enter your office number: '))

# if Office_num >= 100 and Office_num <= 150:
#     print('Valid office id')
# elif Office_num >= 200 and Office_num <= 250:
#     print('Valid office id')
# else:
#     print('invalid office id ')


# Office_num = int(input('Enter your office number: '))


# if (Office_num >= 100 and Office_num <= 150) or (Office_num >= 200 and Office_num <= 250):
#     print('Valid office id')

# else:
#     print('invalid office id ')   #try it later op is wrong


###  nested if
# x = 30
# y = 10
# if x >= y:
#     print('x is greater than y')
#     if x == y:
#         print('x is equal to y')
#     else:
#         print('x is not equal to y')
# else:
#     print("x is not greater than y")


# ****note: whenever there are 3 or more condition we use elif****

# greatest among 3 num
# a = int(input('Enter value of a: '))
# b = int(input('Enter value of b: '))
# c = int(input('Enter value of c: '))
# if a > b:     ### 5 6 1
#     if a > c:
#         print('a is the greatest among 3 ')
#     else:
#         print('c is the greatest among 3')
# elif b > c:
#     print('b is the greatest among 3')
# else:
#     print('c is the greatest among 3')

##* we can not compare floats using == *

## in membership operator in list if we access any value it will check till last element as in list there can be repetation

#membership operators
# barcelona_fc_roster = ['Alves', 'Messi', 'Fabregas']  ## in
# name = input('Enter name to check: ')
# if name in barcelona_fc_roster:
#     print('Found', name, 'on the roster')
# else:
#     print('Not found')
    

# barcelona_fc_roster = ['Alves', 'Messi', 'Fabregas']   ## not in
# name = input('Enter name to check: ')
# if name not in barcelona_fc_roster:
#     print('Not found', name, 'on the roster')
# else:
#     print('found')

# my_dict = {'A':1, 'B':2, 'C':3}
# if 'B' in my_dict:
#     print("B found") 

# if 3 in my_dict:
#     print('found 3')
# else:
#     print('3 not found')  ## we cannot access value directly we need to use its key

##identity operator checks identity is\is not

# w = 500
# x = 500 + 500
# y = w + w
# z = x

# if z is x:
#     print('z and x are bound to same object')  #true
# if z is not y:
#     print('z and y are bound to different objects')#true


# w = 500
# x = 500 + 500
# y = w + w
# z = y

# if z is x:
#     print('z and x are bound to same object') 
# else:
#     print('z and x are bound to different object')
# if z is not y:
#     print('z and y are bound to different objects')
# else:
#     print('z and y are bound to same objects')


# for long string
# str_1 = ("smmmwidnasposwhdhwowhddowwpojwnxb"
#          "cuIPWsniwqiwjmsmnnmjjjjjjjjjjjjjjjjjhhhhh"
#          "hhhhhhhhhhhhhhhhhuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu"
#          "uuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu")
# print(str_1)

# my_list = [1,2,3,
#            4,5,6,
#            7,8,9]
# print(my_list)

# conditional expression

# num = int(input('Enter a number: '))
# num_check = "positive" if num>0 else "negative"
# print(num_check)


##10/12/25

## while loop = entry loop
## a complete cycle of a loop is called iteration

## while loop
 ## 3 stages of loop
    ## 1. initiation 2.condition 3.increment or decrement

# num = int(input('Enter a number: '))
# i = 1
# while i <= num:  #limit 5    #if = 1 and num =5 
#     print(i)                 # 1 <= 5   1   i = 1 + 1   2
#     i = i + 1

# num = int(input('Enter a number: '))
# i = 10
# while i >= num:  
#     print(i)
#     i = i - 1

#similarly
# i = 10     # i >= 1 => i=10; 10 >
# while i >= 1:
#     print(i)
#     i = i - 1
#    # i -= 1 

# num = 5
# i = 1
# fact = 1
# while i <= num:
#     fact = fact * i
#     i = i + 1
# # print(f'Factorial of {num} is {fact}')
# print("factorial of",num, "is",fact)


# total = 0   
# counter = 0
# user_inp = int(input('Enter a number: '))

# while user_inp > 0:
#     total = total + user_inp #0+10; 10+1; 11+6; 17+3;
#     counter = counter + 1
#     user_inp = int(input('Enter a number: '))
# print(f'Average: {total / counter:.0f}\n')

# user_num = int(input('Enter a number: '))
# counter = 1
# while counter <= 10:   #end value = sentinal value
#     print(f'{user_num} X {counter} = {user_num * counter }')
#     counter = counter + 1

# user_num = int(input('Enter a number: '))
# counter = 1
# end_num = int(input('Enter a number: '))
# while counter <= end_num:
#     print(f'{user_num} X {counter} = {user_num * counter}')
#     counter += 1
 

### note: when the problem statement has until then we should use !=


# x = 0 #-----test 
# while x > 0: 
#    print(x, end=' ') 
#    x = x - 1 
# print('Bye')


#11/12/25
#for loop
# for name in ['Swapnil', 'Saie', 'Laxmi']:
#     print(f'hi {name}')

# channels = {'MTV':35,
#             'CNN':28,
#             'FOX':11,
#             'NBC':4,
#             'CBS':12
#             }
# for c in channels:
#     print(f'{c} is on {channels[c]}')

# my_str = ' '
# for character in "Take me to the moon.":
#     my_str += character + '-'
# print(my_str)

# daily_revenues = [
#     2356.23,  #monday
#     1800.12,  #tuesday
#     1792.50,  #wednesday
#     2058.10,  #thursday
#     1988.00,  #friday
#     2002.99,  #satday
#     1890.75   #sunday
# ]

# total = 0
# for day in daily_revenues:
#     total += day
# average = total/len(daily_revenues)
# print(f'Weekly revenue is ${total:.2f}')
# print(f'Daily average is ${average:.2f}')

#range
# for i in range(5):
#     print(i)

# for i in range(1,5):
#     print(i)

# for i in range(0,11,2):
#     print(i)

# for i in range(5,0,-2):
#     print(i)

##nested loop
# for left in range(ord('a'),ord('z')+1):   #ord => num
#     for right in range(ord('a'),ord('z')+1):
#         print(f'{chr(left)}{chr(right)}.com')


#phone number
# user_num = input('Enter a phone number: ')
# phone_num = ' '
# for character in user_num:
#     if('0' <= character <= '9') or (character == '-'):
#         phone_num += character
#     elif ('a' <= character <= 'c') or ('A' <= character <= 'C'):
#         phone_num += '2'
#     else:
#         phone_num += '*'
# print(f'Numbers only: {phone_num}')



#12/12/25
##Break   #stops iteration
# for c in 'python':
#     if c == 'o':
#         break
#     print(c)
# print('done')

##continue  #skips iteration
# for c in 'python':
#     if c == 't':
#         continue
#     print(c)
# print('done')

# names = ['Jayesh','Chetan','Manish','Varsha','Jai']
# num = int(input('Enter a number of names to be printed: '))
# for i in range(len(names)):
#     if i == num:
#         break
#     print(names[i],end= ' ')
# else:
#     print('All names printed')   

#enumerator
# origin = [4,8,10]
# for index, value in enumerate(origin):
#     print(f'Element {index}: {value}')


#functions(**VIMP**)
# argument,parameter
# 3 stages 1)declaration 2)definition 3) call
##input = parameter(variable) and when we assign value to variable its called argument
#displayable/print function
# def print_summary(oid,items,price): #oid is order id
#     print('oid:',oid)
#     print('items:',items)
#     print('price:',price)
# summary = print_summary(42,5,41.5)

# def print_menu():
#     print("Today's menu is: ")
#     print('     1)Ice Cream ')
#     print('     2)Ginger Rasam ')
#     print('     3)quit\n')

# quit_program = False

# while not quit_program:
#     print_menu()
#     choice = int(input('Enter your choice: '))
#     if choice == 3:
#         print('Goodbye!')
#         quit_program = True
#     else:
#         print('Order:',end=' ')
#         if choice == 1:
#             print('Ice Cream')
#         elif choice == 2:
#             print('Ginger Rasam')
#         print()
 
#polymorphism
# def add(x,y):
#     return x + y
# a = add(1,4)
# print(a)
# n = add('torra','Bora')
# print(n)
# f = add(1.2,4.5)
# print(f)

#15/12
##
# def calc_circle_area(circle_diameter):
#     pi_val = 3.14
#     circle_radius = circle_diameter / 2.0
#     circle_area = pi_val*circle_radius*circle_radius  #pi*r^2
#     return circle_area

# # pizza_diameter_1 = 12.0
# # pizza_diameter_2 = 14.0

# total_pizza_area = calc_circle_area(12)+calc_circle_area(14)

# print('A 12 and 14 inch pizza has', end=' ')
# print(f'{total_pizza_area:.2f}', end=' ')
# print('square inches combined')


# CM_PER_INCH = 2.54
# INCHES_PER_FOOT = 12  ##1foot = 12inch

# def height_US_to_cm(feet,inches):
#     total_inches = feet * INCHES_PER_FOOT + inches  
#                     #(feet*INCHES_PER_FOOT) => conversion to inches => inches+inches
#     cm = total_inches * CM_PER_INCH
#     return cm
# i_feet = 6
# i_inches = 4

# centimeters = height_US_to_cm(i_feet,i_inches)
# print('Centimeters:', centimeters)


# def compute_sqr(num_sqr):
#     return num_sqr * num_sqr
# add_sqr = compute_sqr(7) + compute_sqr(5) + compute_sqr(8) #(49 + 25 + 64)
# print(add_sqr)

# import math
# def cala_area(rad):
#     area = math.pi*rad*rad
#     return area
# area1 = cala_area(5)
# print(f'{area1:.3f} sq.cm')
##6.6 stub => pass keyword
##6.7
# def calc_ebay_fee(sell_price):
#     p50 = 0.13
#     p50_to_1000 = 0.05
#     p1000 = 0.02
#     fee = 0.50


#     if sell_price <= 50:
#         fee = fee + (sell_price * p50)
#     elif sell_price <= 1000:
#         fee = fee + (50*p50) + ((sell_price*p50_to_1000))
#     else:
#         fee = fee + (50*p50) + ((1000-50)*p50_to_1000) \
#                   + ((sell_price-1000)*p1000)
#         return fee
# selling_price = float(input('Enter items selling price: '))
# print('eBay fee: $', calc_ebay_fee(selling_price))

#6.8

# when we pass one function in other fuction, the function in parenthesis is executes first

#6.10  ##local and global variable
# employee_name = "N/A"

# def get_name():
#     global employee_name
#     name = input("Enter your name: ")
#     employee_name = name
# get_name()
# print("Employee name is: ",employee_name)
#6.11
#****Scope resolution(imp)
# print(globals())  to get name space global variable(location and memory stuff in json format) in bytes
#precedence
# 1local
# 2global
# 3buit in
#if there is not among above 3 name error

###*imp*
#types of argument
##1)positional argument=> first chi value first la and second chi second la

# def info(name,address):
#     print(f'Hello I am {name}, I am from {address}')
# my_info = info("Laxmi","Nagpur")
# print(my_info)

#output: in o/p we will get none at the end as it is displable function and does not expect return value
#2)keyword (since we declare key so even if we declare the value in different sequence it is executed in correct place)
# def info(name,address):
#     print(f'Hello I am {name}. I live in {address}')
# my_info = info(address="Nagpur",name="saie")
# print(my_info)


#3)default  #limited set of argument
# def info(name="Laxmi",address="Nagpur"):
#     print(f'Hello I am {name}, I am from {address}')
# my_info = info("mira","Nagpur")
# # print(my_info)


#variable length argument/arbitary argument  #unlimited set of argument
# def addition(*nums):
#     sum = 0 
#     for num in nums:
#         sum += num
#     return sum
# print(addition(2,4,5,6,7,8,4,5,4,))
# print(addition(1,2,3))

#key word lenght argument  #unlimited set of argument only it is passed through keys
# def addition(**nums):
#     return sum(nums.values())
# print(addition(num1=2,num2=5,num3=8))

##17/12
#7.1

# my_str = "Bhavesh"
# print(my_str[5])# string slicing
# print(my_str[0:6])   #printing range  #string notation
# # num - 1
# print(my_str[0:-3])
# print(my_str[0:-1])

# my_str = "Jayesh Patel"
# print(my_str[4:7])
# print(my_str[4:8])

# my_str = "Hey Folks"
# print(my_str[:5]) #mentioning the ending point
# print(my_str[5:]) # mentioning only starting point
# print(my_str[1:5])  #declaring starting and ending
# print(my_str[:])  #print all characters in string

#string slice stride
# my_str = 'The fox jumped the brown llama'
# print(my_str[0:10:2])
# print(my_str[1:14:3])

# numbers = "0123456789"
# print(f'All numbers:{numbers[::]}')
# print(f'every even number:{numbers[::2]}')
# print(f'Every third number between 1 to 8: {numbers[1:9:3]}')


#7.2
##field width
# print(f'{"Player Name":16}{"Goals":8}')
# print("-" * 24)
# print(f'{"Sadio Mane":16}{"23":8}')
# print(f'{"Gabriel Jesus":16}{"7":8}')

#< - left aligned >- right align ^ - center

# print(f'{"Player Name":<16}{"Goals":<8}')
# print("-" * 24)
# print(f'{"Sadio Mane":<16}{"23":<8}')
# print(f'{"Gabriel Jesus":<16}{"7":<8}')


#7.3 finding and replacing

# phrase = "One day I will have three goats and three cats"
# phrase =  phrase.replace("One", "eins")
# phrase = phrase.replace("three", "drei",2)
# phrase = phrase.replace("three", "drei",1)
# phrase = phrase.replace("cat","calf")
# print(phrase)

##find
# my_str = 'Boo Hoo!'
# print(my_str.find('!'))
# print(my_str.find('oo',2))
# print(my_str.find('oo',2,4))  #-1 if not found #mistake

#methods
# txt = '       python academy'
# print(txt.capitalize())
# x = txt.lower()
# print(x)
# x = txt.upper()
# print(x)
# x = txt.strip()  #removes uneccessary space
# print(x)
# x = txt.title()
# print(x) # converts first letter of each word in upper case

##split
# string = 'Music/artist/song.mp3'
# my_token = string.split('/')
# print(my_token)

# string = 'Music artist song.mp3'
# my_token = string.split()
# print(my_token)

##join

# x_1 = ['I','love','python']
# seperator = ' '
# x_2 = seperator.join(x_1)
# print(x_2)

#18/12/25
#8.1
# list_cr = list('abc')
# print(list_cr)
# print(list_cr[1+1])

# my_list = [1,5,7,6,9,4]
# # my_list.sort()
# # print(my_list)
# my_list.reverse()
# print(my_list)

# user_input = input('Enter a number: ')
# tokens = user_input.split()
# print('tokens are:',tokens)

# nums = []
# for token in tokens:
#     nums.append(int(token))
# print(nums)

# max_num = None
# for num in nums:
#     if(max_num == None) and (num % 2 == 0):
#         max_num = num
#     elif(max_num != None) and (num > max_num) and (num % 2 == 0):
#         max_num = nums
# print('Greates max even is:',max_num)    ## error


#nested list
# nested_list = [[1,2],
#                [3,4]
#               ]
# print(nested_list[0][0])  #[row][column]
# print(nested_list[1][1])
    
#slicing => [start,end]
#stride => [start,end,step]

# my_list = [1,2,3,4,5,6,7,8,9]
# print(my_list[0::2])  #1st nantar cha every second number

# my_list = [3.2,5.0,16.5,12.25]

# for i in range(len(my_list)):
#     my_list[i]+=10
# print(my_list)



#Comprehensive variable
#list_name = [(i + 5) for i in desire_list]
#i+5 => expression i => iterable variable desried_list => is the list in which i traverse

# my_list = [10,20,30]
# list_plus_5 = [(i+5) for i in my_list]
# print(list_plus_5)

#Conditional list comprehension example
# numbers = [int(i) for i in input('Enter numbers: ').split()]

# even_num = [i for i in numbers if(i % 2) == 0]
# print('Even numbers only: ',even_num)


#***In terms of string or char the sorting happens according to unicode***

# numbers = [int(i) for i in input('Enter numbers: ').split()]
# sorted_num = sorted(numbers)
# print('\nOriginal numbers: ', numbers)
# print('Sort numbers: ',sorted_num)


#sorting with key => in this upper case, lower case, unicode, ascii code dosnt matter it sorts from a to z
# names = ['Ram','shyam','krishna','Laxman']
# print(names)
# no_key_sort = sorted(names)
# print('Sorting without key:',no_key_sort)
# key_sort = sorted(names, key=str.lower)
# print('Sorting with keys: ',key_sort)/

# my_list = [[25], [15,25,35], [10,15]]
# sorted_list = sorted(my_list, key=max)
# print(sorted_list)

# Update and del method in dictionaries
# my_dict = {'apple': 10,
#            'banana': 3,
#            'orange': 7,
#            }

# print(my_dict)
# my_dict['mango']=8
# print(my_dict)
# my_dict.update(apple=15,mango=20)
# print(my_dict)
# my_dict['Kiwi']=24
# print(my_dict)
# del my_dict['banana']
# print(my_dict)
# # if 'orange' in my_dict:
# #     print('It\'s in dict')
# # else:
# #     print('not in dict')

# if 'Banana' in my_dict:
#     print('Yes in dict')
# else:
#     print('not in')



#with the help of dict() create new dictionary
#.item() accesses the whole dict

# num_calories = dict(Coke=90,Coke_zero=0,Pepsi=94)
# for soda,calories in num_calories.items():    #for accessing key+value
#     print(f'{soda}:{calories}')

# for soda in num_calories.keys():  #for accessing only keys
#     print(soda)

# for calories in num_calories.values():  #for accessing only value
#     print(calories)

# for key,value in enumerate(num_calories):
#     print(key,'--->',value)

# student = {}
# print(type(student))
# student['Aman']={'Grade':'A+','StudentId':22345}
# print(student)
# print(f'Grade: {student["Aman"]["Grade"]}')


# student_record = {
#                    "Jay":{"age": 20,"grade": "A","subjects":["Math","Science","English"]},
#                    "Ajay":{"age": 22,"grade":"B","subjects":["History","Civics","DP"]},
#                    "Bob":{"age": 21,"grade":"A","subjects":["Physics","Economics","DSD"]}
#                  } 
# print(student_record)
# for k,v in student_record.items():
#     print(f'{k}:{v}')
# print(student_record["Jay"]["age"])
# print(student_record["Ajay"]["subjects"][2])


#object = instance
#Name of class has first capital letter
#we can call class out of by using variable
#object => state(what is in it)  behaviour(usecase)
#abstraction/encapsulation => to show simplicity and hide complexity


# class Person:
#     def say_hi(self):
#         print('Hi! How are you')

#method 2
# p = Person
# p.say_hi()
#method 1
# Person().say_hi()

#init => we dont need to explicitly call it or invoke it
# class Person:
#     def __init__(self,fname,lname):  # two underscore before and after (_ _)
#         self.fname = fname
#         self.lname = lname
#     def say_hi(self):
#         print(f'Hello I am {self.fname} {self.lname}')
# a = Person("Swapnil","Bhagwat")
# a.say_hi()
# b = Person("Saie","Gulkari")
# b.say_hi()


# class Time:
#     def __init__(self):
#         self.hours = 0  #hr,min=attributes  #attributes,variables are same
#         self.minute = 0
# my_time = Time()  #my_time => instance

# print(f'{my_time.hours} hours', end=' ')
# print(f'{my_time.minute} minutes')

# my_time.hours = 7
# my_time.minute = 15

# print(f'{my_time.hours} hours', end=' ')
# print(f'{my_time.minute} minutes')

# class Time:
#     def __init__(self):
#         self.hours = 0  #hr,min=attributes  #attributes,variables are same
#         self.minute = 0
#     def print_time(self):
#         print('Hours: ',self.hours,end=' ')
#         print('Minutes: ',self.minute,end=' ')

# time1 = Time()
# time1.hours = 7
# time1.minute = 15

# time1.print_time()


# class Employee:
#     def __init__(self):
#         self.wage = 0
#         self.hours_worked = 0
#     def calculate_pay(self):
#         return self.wage * self.hours_worked
# alice = Employee()
# alice.wage = 9.25
# alice.hours_worked = 35
# print(f'Alice earned {alice.calculate_pay()}')


# class Employee:
#     def __init__(self, name, wage=8.25, hours=20):
#         self.name = name
#         self.wage = wage
#         self.hours = hours

# todd = Employee('Todd')
# jason = Employee('Jason')
# tricia = Employee('Tricia', wage=12.50, hours=40)
# Employee = [todd, jason, tricia]

# for e in Employee:
#     print(f'{e.name} earns {e.wage*e.hours:.2f} per week')


#10 Exception handling

#10.2 multi except
# a = int(input())
# b = int(input())
# try:
#    division = a/b
#    print(division)
# except ZeroDivisionError:
#    print('Can not be divided by 0')
# except ValueError:
#    print('Invalid Input')
# except NameError:
#    print('Variable not found')

#we can give nick name to multiple error to increase its reusability in code
#10.3
# a = int(input())
# b = int(input())
# try:
#    division = a/b
#    print(division)
#    raise ZeroDivisionError 
# except (ZeroDivisionError,NameError,ValueError) as obj:   #10.4
#    print(obj)


#10.5
#finally
#syntax
   #try
   #except
   #finally

def divide(a,b):
   z = -1
   try:
      z = a/b
   except ZeroDivisionError:
      print('Cannot divide by zero')
   finally:
      print('Result is',z)
divide(10,0)  # call function at end


#in custom error add 'error' in end

# class LessThanZeroError(Exception):
#    def __init__(self, value):
#       self.value = value
# my_num = int(input('Enter number: '))

# if my_num < 0:
#    raise LessThanZeroError('my_num must be greater than 0')
# else:
#    print('my_num:',my_num)
      



        
#functions
# def greet():
#     print("Welcome to python functions!")
# greet()

# def greet_user(name):
#     print("Hello,",name)
# greet_user("shama")

# #function arguments types
# def add(a,b):
#     print("sum is:",a+b)
# add(5,10)

# #keywords arguments
# def introduce(name,age):
#     print(f"my name is {name} and I am {age} years old")
# introduce(age = 18,name = "shama")

# #default arguments
# def greet(name = "guest"):
#     print("Hello,",name)
# greet()
# greet("shama")

#examples
#multiples
# def mul(a,b):
#     print("mul is:",a * b)
# mul(12,13)

#even or odd
# def function(number):
#     if number % 2 == 0:
#         print(f"the given {number} is an even number")
#     else:
#         print(f"the given {number} is an odd number")
# number = int(input("enter a number: "))
# function(number)


#factorial of number
# num = int(input("enter number: "))
# def factorial(num):
#     result = 1
#     for i in range(1,num+1):
#         result*=i
#     return result
# print(factorial(num))


#Largest of three number(a,b,c)
# n1=int(input("enter first number:"))
# n2=int(input("enter second number:"))
# n3=int(input("enter third number:"))
# def largest_of_three(a,b,c):
#     if a>=b and a>=c:
#         return a
#     elif b>=a and b>=c:
#         return b
#     else:
#         return c
# print(largest_of_three(n1,n2,n3))


# #reverse_string(s)
# str=input("enter string:")
# def reverse_string(s):
#     return s[::-1]
# print(reverse_string(str))


#vowels(a,e,i,o,u)
# word = input('enter your name:')
# def count_vowels(word):
#     vowels="aeiouAEIOU"
#     count =0
#     for char in word:
#       if char in vowels:
#         count+= 1
#     return count
# print(count_vowels(word))


#Higher order functions
#Map
# def square(x):
#     return x*x
# numbers = [1,2,3,4,5]
# squared=list(map(square,numbers))
# print(squared)

# #filter
# def is_even(x):
#     return x%2==0
# numbers=[1,2,3,4,5,6]
# even_numbers=list(filter(is_even,numbers))
# print(even_numbers)

# #reduce
# from functools import reduce
# def add(x,y):
#     return x+y
# numbers=[1,2,3,4,5]
# sum_numbers=reduce(add,numbers)
# print(sum_numbers)


"""Practice Questions
1. 2. Why are functions advantageous to have in your programs?
When does the code in a function execute: when the function is
defined or when the function is called?
3. 4. 5. What statement creates a function?
What is the difference between a function and a function call?
How many global scopes are there in a Python program? How many
local scopes?
6. What happens to variables in a local scope when the function
call returns?
7. 8. What is a return value? Can a return value be part of an expression?
If a function does not have a return statement, what is the return
value of a call to that function?
9. How can you force a variable in a function to refer to the
global variable?
10. What is the data type of None?
11. What does the import areallyourpetsnamederic statement do?
12. If you had a function named bacon() in a module named spam, how
would you call it after importing spam?
13. 14. How can you prevent a program from crashing when it gets an error?
What goes in the try clause? What goes in the except clause?
"""

#Why are functions advantageous to have in your programs?
"""if we don't use functions then while using the globle variable and if we mistakenly changed that value then it would be very hard for us to find where exactly we caused the error also functions helps us to make recursion calls """
#When does the code in a function execute: when the function is
#defined or when the function is called?
#the code inside the function is excuted when the function is called not when it definied also there is no meaning of defining a function becuase if we aren't calling it also we can''t  access its local variable and local scop code
#What statement creates a function?
#To create a function we use keyword def and then name of the function with (arguemtns inside it ) then semicolon then the local scop code of the function
#What is the difference between a function and a function call?
#function is just a blue print without call it just meant nothing so if we want to see the what does a function means we call and then check it
#How many global scopes are there in a Python program? How many local scopes?
# I didn't understand this question ??😭
#What happens to variables in a local scope when the function call returns?
#The value of the local variable ends there and finshes there we can't access in the global scope or any other different functions
#What is a return value? Can a return value be part of an expression?
#a return value something which functions returns it can be number any data structures, yes a return value can be part of a expression;
#If a function does not have a return statement, what is the return value of a call to that function?
#in python if a function doesn't have a return keyword with some value then that function will return None
#How can you force a variable in a function to refer to the global variable?
#for this we also have to make a global variable so that we can set that variables value to that global variable value
#hat is the data type of None?
#The data type of None is NoneType data type
#What does the import areallyourpetsnamederic statement do?
#I don't know that?
#If you had a function named bacon() in a module named spam, how would you call it after importing spam?
# import spam
#spam.bacon(required arguments)

#How can you prevent a program from crashing when it gets an error? What goes in the try clause? What goes in the except clause?
# To prevent a program from crashing we use try and except keywords also known as exception handling so in the try block the code which we have to perfrom we write and in the exception block if the code in the try is giving a error then we write anything relevent to that error what can be possible erorr

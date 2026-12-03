1. What are the two values of the Boolean data type? How do you
write them? 
    True and false and we can write like -> True and False

2. What are the three Boolean operators? 
    Three boolean operators are and , or , not

3. Write out the truth tables of each Boolean operator (that is, every
possible combination of Boolean values for the operator and what
they evaluate to).
    T and T -> T 
    T and F -> F
    F and F -> F
    T or T -> T
    T or F -> T
    F or F -> F

4. What do the following expressions evaluate to?
    (5 > 4) and (3 == 5) -> F
    not (5 > 4) -> F
    (5 > 4) or (3 == 5) -> T
    not ((5 > 4) or (3 == 5)) -> F
    (True and True) and (True == False) -> F
    (not False) or (not True) -> T

5. What are the six comparison operators?
    The six comparison operators are -> 
    == , > , <, !-, <= , >= don't include boolean operators in this case

6. What is the difference between the equal to operator and the assignment operator?
    The difference between the equal to operator (==) and the assignment
    operator (=) is , (==) this operator checks if two values are equal or 
    not then give us a boolean value or the (=) this operator assigns the 
    value of a variable.

7. Explain what a condition is and where you would use one.
    A condition checks truthy and falsy values if the condition is true then 
    it will run the code block inside it or the clause but if the given 
    condition is false then it won't run the code below it 

8. Identify the three blocks in this code:
    spam = 0
    if spam == 10:
        print('eggs')
        if spam > 5:
            print('bacon')
            else:
                print('ham')
            print('spam')
        print('spam')
    first code block is -> 
    else:
                print('ham')
    second code block is-> 
    if spam > 5:
            print('bacon')
            else:
                print('ham')
            print('spam')
    third code block is->
    if spam == 10:
        print('eggs')
        if spam > 5:
            print('bacon')
            else:
                print('ham')
            print('spam')
        print('spam')

9. Write code that prints Hello if 1 is stored in spam, prints Howdy if 2 is
stored in spam, and prints Greetings! if anything else is stored in spam
    spam  = random.randint(1,2)
    if span == 1:
        print('Hello')
    else if span == 2:
        print('Howdy')
    else:
        print('Greetings!')

10. What keys can you press f your program is stuck in an infinite loop?
    If the program is stuck in an infinite loop then i can control + c this will stop the running programe

11. What is the difference between break and continue?
    The key difference between the break and continue is break ends the loop clause and move to the next code 
    below the loop while the continue skips the current iteration and below it and again comes back to the loop

12. What is the difference between range(10), range(0, 10), and range(0, 10, 1)
in a for loop?
    These loops are almost same the key differnce can be their argumentes some of themm have some default 
    arguments while in the last one the argument is given

13. Write a short program that prints the numbers 1 to 10 using a for loop.
    Then write an equivalent program that prints the numbers 1 to 10 using
    a while loop
    for i in range(1,11,1):
        print(i)
    i = 1
    while i < 11:
        print(i)
        i = i + 1

14. If you had a function named bacon() inside a module named spam, how
would you call it after importing spam?
    import spam
    spam.bacon(required arguments)
    OR 
    from spam import * 
    bacon(required arguments)

def spam(divideBy):
    try:
        return 42/divideBy
    except:
        print('Invalid argument')
    
print(spam(2))
print(spam(12))
print(spam(23))
print(spam(0))
while True:
    name = input('Enter your name: ')
    if name != 'Joe':
        continue

    print('Hello Joe , What is your password? (It is a fish)')
    password = input('Enter your password: ')

    if password == 'swordfish':
        break
print('Access granted')
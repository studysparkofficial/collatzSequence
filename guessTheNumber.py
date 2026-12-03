import random
secret = random.randint(1,20)

#take a guess

for guessTaken in range(1,7):
    print('Take a guess: ')
    response = int(input())
    if response < secret:
        print('Your guess is too low.')
    elif response > secret:
        print('Your guess is too high')
    else:
        break
if response == secret:
    print('Good job , You guessed my number  '+ str(secret)+'')
else:
    print('blalblalbla')
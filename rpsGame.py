import random,sys

print('ROCK, PAPER, SCISSORS')

wins = 0
losses = 0
ties = 0

while True:
    print('%s Wins, %s Losses, %s Ties' %(wins,losses,ties))
    while True:
        playerMove = input('Enter your move: (r)ock (p)aper (s)cissors or (q)uit \n')
        print()
        if playerMove == 'r':
            print('ROCK versus...')
            break
        elif playerMove == 'p':
            print('PAPER versus...')
            break
        elif playerMove == 's':
            print('SCISSORS versus...')
            break
        elif playerMove == 'q':
            sys.exit()
        print('Type one of r, p, s, or q.')

    computerMove = random.randint(1,3)
    if computerMove == 1:
        print('ROCK')
    elif computerMove == 2:
        print('PAPER')
    elif computerMove == 3:
        print('SCISSORS')
    if computerMove == 1 and playerMove == 'r' | computerMove == 2 and playerMove == 'p' | computerMove == 3 and playerMove == 's':
        print('It is a tie!')
        ties = ties + 1
    elif computerMove == 1 and playerMove == 'p':
        print('You win')
        wins = wins + 1
    elif computerMove == 2 and playerMove == 'r':
        print('You loss')
        losses = losses + 1
    elif computerMove == 1 and playerMove == 's':
        print('You loss')
        losses = losses + 1
    elif computerMove == 3 and playerMove == 'r':
        print('You win')
        wins = wins + 1
    elif computerMove == 2 and playerMove == 's':
        print('You win')
        wins = wins + 1
    elif computerMove == 3 and playerMove == 'p':
        print('You loss')
        losses = losses + 1
    
    

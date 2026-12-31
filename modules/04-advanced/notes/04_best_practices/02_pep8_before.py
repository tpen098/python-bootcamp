import random,math
MaxRolls=3
def RollDice( sides ):
  if sides==6 : return random.randint(1,sides)
  else:
    return math.ceil(random.random()*sides)
for i in range(MaxRolls): print( RollDice(6) )

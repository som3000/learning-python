import random
 
def get_choices():
  playerChoice = input("Enter your weapon (rock, paper, scissors) : ")
  options = ["rock", "paper", "scissors"]
  comChoice = random.choice(options)
  choices = {"Computer" : comChoice, "Player" : playerChoice}
  return choices

def check_win(player, computer) :
  winner = {"paper" : "scissors", "scissors" : "rock", "rock" :"paper"}
  print("YOU CHOOSE : " + player)
  print("COMPUTER CHOOSE : " + computer)
  if player == computer :
    return "it's a TIE !!"
  
  elif winner[computer] == player:
    return "YOU WON !!"
  else:
    return "YOU LOST !!   SUCKER !!"

choices = get_choices()
status = check_win(choices["Player"], choices["Computer"])
print (status)
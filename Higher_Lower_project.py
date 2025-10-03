#HIGHER LOWER GAME
import random
import os
import game_art
import Highest_followers
print("Welcome to higher Lower Game.")
print(game_art.game_logo)

score = 0

def account_info(account):
    name = account["Name"]
    occupation = account["Occupation"]
    return f"{name},a {occupation}"
def check_answer(guess,followers_1,followers_2):
    if followers_1 > followers_2:
        if guess == 1:
            return True
        else:
            return False
    else:
        if guess == 2:
            return True
        else:
            return False
account_2 = random.choice(Highest_followers.peoples_list)        
continuing = True  
while continuing: 
    account_1 = account_2
    account_2 = random.choice(Highest_followers.peoples_list)
    while account_1 == account_2:
         account_2 = random.choice(Highest_followers.peoples_list)
    print(f"compare1: {account_info(account_1)}")
    print(game_art.vs_logo)
    print(f"compare2: {account_info(account_2)}")
    guess = int(input("type 1 or 2"))
    followers_account_1 = account_1["Followers"]
    followers_account_2 = account_2["Followers"]
    print(followers_account_1)
    print(followers_account_2)
    is_correct = check_answer(guess,followers_account_1,followers_account_2)
    os.system('clear')
    if is_correct == True:
        score += 1
        print(f" you guessed correct and your score is {score}")
    else:
        print(f"you are wrong and your score is {score}")
        continuing = False
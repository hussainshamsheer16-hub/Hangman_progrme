import random
from wordslist import words_list
from stages import hangman_stages
from logos import hangman_logos
logo=random.choice(hangman_logos)

print(logo)

choosed=random.choice(words_list).lower()

print(choosed)
lives =6
gameover=False
newlist=[]

for _ in range(len(choosed)):
    newlist += "_"
    
while not gameover:
    guessletter=input("plese enter guess letter;").lower()
    for position in range (len(choosed)):
        letter=choosed[position]
        if letter== guessletter:
            newlist[position]=letter
        if guessletter not in choosed:
            lives-=1
            if lives==0:
    
                print("you kill a person")
gameover=True
                
print(hangman_stages)
print(newlist)
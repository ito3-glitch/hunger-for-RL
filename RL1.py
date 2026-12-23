import random
import time
#small RL project inspired by the video "reinforcement learning : essentiel concepts" by StatQuests with Josh Starmer

p_norm = 50 #the probability to go to norm's fry hut is of 50%
new_p_norm = None

p_squatch = 50 #same for squatch's fry shack
new_p_squatch = None

Learning_Rate = 0.1 #I will keep a fixed Learning Rate out of convenience

loops = int(input("how many times do you wanna test these 2 restaurant ? : ")) #the user chooses how long the experience will last

for a in range(loops):

    choice = random.randint(0, 100) #the model chooses randomly where it will go by getting a number between 0 and 100 and depending on the probability of the restaurants, u woud go to one or the other

    if choice <= p_norm:

        norm_satif = random.choices([0, 100], weights = [0.2, 0.8])[0] #we choose if we were satisfied or not by the order, but we favorise to be satisfied bt adding weights
        new_p_norm = p_norm + (Learning_Rate * (norm_satif - p_norm)) #formula that changes the probability to go to norm's fry hut
        p_norm = round(new_p_norm)

        new_p_squatch = 100 - p_norm #so since we change one probability we change the other
        p_squatch = new_p_squatch
        print(f"the probability to go to norm's is of {p_norm}% and to go to squatch's is {p_squatch}%")

    else: #and we do the same if we land on squatch's fry shack

        squatch_satif = random.choices([0, 100], weights = [0.8, 0.2])[0]
        new_p_squatch = p_squatch + (Learning_Rate * (squatch_satif - p_squatch))
        p_squatch = round(new_p_squatch)

        new_p_norm = 100 - p_squatch
        p_norm = new_p_norm
        print(f"the probability to go to norm's is of {p_norm}% and to go to squatch's is {p_squatch}%")

    time.sleep(1)
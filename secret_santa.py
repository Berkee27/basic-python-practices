import random
names = ["Berke", "Efe", "Hasan", "Alp", "Umut","Hüseyin"]

def gift_raffle():
    who_takes = names.copy()
    who_gives = names.copy()
    while len(who_takes) > 0:
        taking_index = random.randint(0, len(who_takes) - 1)
        giving_index = random.randint(0, len(who_gives) - 1)
        #prevent to give yourself
        while who_takes[taking_index] == who_gives[giving_index]:
            taking_index = random.randint(0, len(who_takes) - 1)
            giving_index = random.randint(0, len(who_gives) - 1)

        print(who_gives[giving_index], "is giving gift to", who_takes[taking_index])
        del who_takes[taking_index]
        del who_gives[giving_index]
        #who_takes.remove(who_takes[taking_index])
        #who_gives.remove(who_gives[giving_index])
        print("--------------------------------")
gift_raffle()
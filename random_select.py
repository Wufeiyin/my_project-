players = ['桂如星','王精锐','孙玮辰','刘思缘','郑卓冉','蒋雨君']
ghosts = {}
import random
count = int(input('本局鬼的数量？ '))
     

def random_select(alist,count):
     chosen_ghosts = random.sample(alist, count)
     for i in chosen_ghosts:
        ghosts[i] = 0
        players.remove(i)
random_select(players,count)   
people = players
print(f"本局人类：{people}")
print(f"本局鬼：{ghosts}")     
import datetime
import threading
import time
import random
current_time = str(datetime.datetime.now().time())
players = ['张雨霏','桂如星','邓佳','王精锐','孙玮辰','刘思缘','郑卓冉']
people = ['官子杰']
ghosts = {'刘思缘': 2, '蒋雨君': 1, '郑卓冉': 0, '孙玮辰': 0, '桂如星': 0}
controlled_people = {}  # 记录被控的人和他们的计时器
invincible_ = {}
highest_multiplier = 6

     
def timer(object):

    print(f"\n{object}已解除控制！")
    if object in controlled_people:
        del controlled_people[object]
        print(f"\n{object}进入十分钟无敌！")
        timer_ = threading.Timer(600, invincible,[object])  # 300秒 = 5分钟
        timer_.start()
                  # 记录被控的人和计时器
        invincible_[object] = timer_
            
def invincible(aghost):
    print(f"\n{aghost}已解除无敌！")
    del invincible_[aghost]
    

def record_helper():
    global highest_multiplier
    main_loop = True
    

   
   
    while people:
          controlled_person = input("\n1 有鬼被控了？ 2 有人被抓了？ 3 有鬼转为人？ quit()强制结束 请输入： ")
          if controlled_person == 'quit()':
             break
          if controlled_person == str(1):
             maybe = input("谁被控了？ ")
             if maybe == 'quit()':
                 continue
             elif maybe not in ghosts:
                print(f"无效！{maybe}不在游戏中或已被抓！")
             elif maybe in controlled_people.keys():
                 print(f"无效！{maybe}正处于被控状态！")
             elif maybe in invincible_:
                 print(f"无效！{maybe}正处于无敌时间！")    
             else:    
                  print(f'{maybe}被控制啦！！！将在五分钟后解除控制！')
                  timer_ = threading.Timer(300, timer,[maybe])  # 300秒 = 5分钟
                  timer_.start()
                  # 记录被控的人和计时器
                  controlled_people[maybe] = timer_
          if controlled_person == str(2):
      
             caught_person = input('\n谁被抓到了？ ')
             if caught_person == 'quit()':
                 continue
             while caught_person not in people:
                 print("无效！请正确输入名字！")
                 caught_person = input('\n谁被抓到了？ ')
                 if caught_person == 'quit()':
                    break
             if caught_person == 'quit()':
                continue    
           
                 
             the_ghost = input('谁抓到的？ ')
             if the_ghost == 'quit()':
                 continue
             if the_ghost in controlled_people:
                 print(f"\n无效！{the_ghost}处于被控制状态！")
                 continue
             while the_ghost not in ghosts:
                 print("无效！请正确输入名字！")
                 the_ghost = input('谁抓到的？ ')
                 if the_ghost == 'quit()':
                    break
             
             if the_ghost == 'quit()':
                 continue
             
             print(f"\n{caught_person}在{str(datetime.datetime.now().time())}被抓到啦！")
    
             people.remove(caught_person)
             ghosts[caught_person] = 0
             ghosts[the_ghost] = ghosts[the_ghost] + 1
             highest_multiplier = highest_multiplier - 1
             if highest_multiplier <= 1:
                highest_multiplier = 1
          if controlled_person == str(3):
             two = input('1 投胎  2 小巧思 ')
             if two == str(2):
                 that_ghost = input('谁要投胎？ ')
                 if that_ghost == 'quit()':
                      continue
                 while that_ghost not in ghosts:
                       print("无效！请输入正确的名字！")
                       that_ghost = input('谁要投胎？ ')
                       if that_ghost == 'quit()':
                            break
                 if that_ghost == 'quit()':
                      continue
                 del ghosts[that_ghost]
                 people.append(that_ghost)  
                 
             elif two == str(1):
                 that_ghost = input('谁要投胎？ ')
                 if that_ghost == 'quit()':
                      continue
                 while that_ghost not in ghosts:
                                print("无效！请输入正确的名字！")
                                that_ghost = input('谁要投胎？ ')
                                if that_ghost == 'quit()':
                                   break
                 if that_ghost == 'quit()':
                      continue               
                 if ghosts[that_ghost] < 3:
                             print(f"\n{that_ghost}的战绩还不够哦")
                             continue
                 del ghosts[that_ghost]
                 people.append(that_ghost)   
                          
                           
                      

          print(f"\n\t当前的人：{people}")
          print(f"\t当前的鬼：{list(ghosts.keys())}")
          print(f"\t当前鬼的战绩：{list(ghosts.items())}")
          print(f"\t当前可用最大倍率：{highest_multiplier}")
    print('游戏结束！')
    print(f"恭喜{caught_person}同学成为本局的“耐抓王”！")
    the_king_of_ghosts_score = max(ghosts.values())
    the_king_of_ghosts = [key for key, value in ghosts.items() if value == the_king_of_ghosts_score]
    print(f"恭喜{the_king_of_ghosts}同学成为本局的“淘汰王”！")    

#鬼转人操作：quit（） del ghosts(鬼名) people.append(鬼名)


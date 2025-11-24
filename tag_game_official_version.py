import datetime
import threading
import time
import random
current_time = str(datetime.datetime.now().time())
people = {}
ghosts = {}
controlled_people = {}  # 记录被控的人和他们的计时器
invincible_ = {}
highest_multiplier = 6
count = 0
controller = {}

def random_select(d):
     print("开始随机")
     global count
     chosen_ghosts = random.sample(list(people.keys()), count)
     for i in chosen_ghosts:
          del people[i]
          ghosts[i] = 0
     print(f"本局的鬼为{list(ghosts.keys())}")      


def set(l):
     global people
     global count
     global controller
     player = 0
     while player != '结束':
          player = input('请输入本局玩家（每次一位）： ')
          if player == '撤销':
               if not people:
                    print("杀光光啦...")
                    continue
               people.popitem()
               print(f"\n\t已撤回上次添加！")
               continue
          if player in people:
               print(f"无效！{player}已在玩家列表中！")
               continue
          if player == '结束':
               continue     
          people[player] = 0
          print(f"\t已成功将{player}加入玩家列表！\n\t输入“撤销”撤回上一步操作\n\t输入“结束”完成选人！\n请继续输入")
     controller = people.copy()     
     choice = input("\n1 自选本局的鬼  2 随机选择本局的鬼 ")
     if choice == '2':
        count = int(input('本局鬼的数量？ '))
        while count >= len(list(people.keys())):
             print("不可以全员都是鬼呀！")
             count = int(input("重新输入： "))
        random_select(people)
     if choice == '1':
          g = ''
          while g != '结束':
               g = input("\n请输入本局的鬼： ")
               if g not in list(people.keys()) and g != '结束':
                    print("无效！请正确输入名字！")
                    continue
               if g in list(people.keys()):
                    del people[g]
                    ghosts[g] = 0
                    print(f"\n已将{g}加入鬼列表！请继续输入！\n输入'结束'完成选鬼")
               if g == '结束':
                    break     

     record_helper()

def timer(object):

    print(f"\n{object}已解除控制！")
    if object in controlled_people:
        del controlled_people[object]
        print(f"\n{object}进入五分钟无敌！")
        timer_ = threading.Timer(300, invincible,[object])  # 300秒 = 5分钟
        timer_.start()
                  # 记录被控的人和计时器
        invincible_[object] = timer_
            
def invincible(aghost):
    print(f"\n{aghost}已解除无敌！")
    del invincible_[aghost]

def record_helper():
    global highest_multiplier
    print('十分钟后游戏正式开始！')
    
    

   
   
    while people:
          controlled_person = input("\n1 有鬼被控了？ 2 有人被抓了？ 3 有鬼转为人？ quit()强制结束 请输入： ")
          if controlled_person != '1' and controlled_person !='2' and controlled_person !='3':
               print("敲数字哇qwq")
               continue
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
                  hero = input("谁控制的？ ")
                  while hero not in list(people.keys()):
                        
                       print("无效！请正确输入名字！")
                       hero = input("谁控制的？ ")

                  print(f'{maybe}被控制啦！！！将在两分钟后解除控制！')
                  controller[hero] += 1
                  people[hero] += 1
                  timer_ = threading.Timer(120, timer,[maybe])  # 300秒 = 5分钟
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
    
             del people[caught_person]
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
                 people[that_ghost] = 0  
                 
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
                 people[that_ghost] = 0
                          
                           
                      

          print(f"\n\t当前的人：{list(people.keys())}")
          print(f"\t当前的鬼：{list(ghosts.keys())}")
          print(f"\t当前鬼的战绩：{list(ghosts.items())}")
          print(f"\t当前人的控鬼次数：{list(people.items())}")
          print(f"\t当前可用最大倍率：{highest_multiplier}")
    print('游戏结束！')
    print(f"恭喜{caught_person}同学成为本局的“耐抓王”！")
    the_king_of_ghosts_score = max(ghosts.values())
    the_king_of_ghosts = [key for key, value in ghosts.items() if value == the_king_of_ghosts_score]
    the_king_of_control_number = max(controller.values())
    the_king_of_control = [key for key,value in controller.items() if value == the_king_of_control_number ]
    print(f"恭喜{the_king_of_control}同学成为本局的“控鬼王”！")

    print(f"恭喜{the_king_of_ghosts}同学成为本局的“淘汰王”！")
    i = input('感谢参与debug qwq')    

#鬼转人操作：quit（） del ghosts(鬼名) people.append(鬼名)
set(people)


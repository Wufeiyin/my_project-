import datetime
import threading
import time
import random
current_time = str(datetime.datetime.now().time())
people = {}
ghosts = {}
people_id_map = {}  # 新增：数字到人名的映射
ghost_id_map = {}  # 新增：数字到鬼名的映射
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
          # 为每个鬼分配ID
          ghost_id = len(ghost_id_map) + 1
          ghost_id_map[ghost_id] = i
     print(f"本局的鬼为{list(ghosts.keys())}")      

def get_ghost_name(input_str):
    """将输入转换为鬼名，支持数字ID或直接输入名字"""
    global ghost_id_map
    
    # 尝试将输入转换为数字
    try:
        ghost_id = int(input_str)
        if ghost_id in ghost_id_map:
            return ghost_id_map[ghost_id]
        else:
            print(f"无效的鬼ID: {ghost_id}")
            return None
    except ValueError:
        # 如果不是数字，检查是否是鬼名
        if input_str in ghosts:
            return input_str
        else:
            print(f"无效的鬼名: {input_str}")
            return None

def get_person_name(input_str):
    """将输入转换为人名，支持数字ID或直接输入名字"""
    global people_id_map
    
    # 尝试将输入转换为数字
    try:
        person_id = int(input_str)
        if person_id in people_id_map:
            return people_id_map[person_id]
        else:
            print(f"无效的人ID: {person_id}")
            return None
    except ValueError:
        # 如果不是数字，检查是否是人名
        if input_str in people:
            return input_str
        else:
            print(f"无效的人名: {input_str}")
            return None

def set(l):
     global people
     global count
     global controller
     global people_id_map
     global ghost_id_map
     player = 0
     player_id = 1  # 初始化玩家ID
     while player != '结束':
          player = input('请输入本局玩家（每次一位）： ')
          if player == '撤销':
               if not people:
                    print("杀光光啦...")
                    continue
               # 移除最后添加的玩家及其ID
               last_player = list(people.keys())[-1]
               del people[last_player]
               # 从ID映射中移除
               for pid, pname in list(people_id_map.items()):
                   if pname == last_player:
                       del people_id_map[pid]
                       break
               print(f"\n\t已撤回上次添加！")
               continue
          if player in people:
               print(f"无效！{player}已在玩家列表中！")
               continue
          if player == '结束':
               continue     
          people[player] = 0
          # 为每个玩家分配ID
          people_id_map[player_id] = player
          player_id += 1
          print(f"\t已成功将{player}加入玩家列表！\n\t输入"撤销"撤回上一步操作\n\t输入"结束"完成选人！\n请继续输入")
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
          ghost_id = 1  # 初始化鬼ID
          while g != '结束':
               g = input("\n请输入本局的鬼： ")
               if g not in list(people.keys()) and g != '结束':
                    print("无效！请正确输入名字！")
                    continue
               if g in list(people.keys()):
                    del people[g]
                    ghosts[g] = 0
                    # 为每个鬼分配ID
                    ghost_id_map[ghost_id] = g
                    ghost_id += 1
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
    global people_id_map
    global ghost_id_map
    print('十分钟后游戏正式开始！')
    
    while people:
          controlled_person = input("\n1 有鬼被控了？ 2 有人被抓了？ 3 有鬼转为人？ quit()强制结束 请输入： ")
          if controlled_person != '1' and controlled_person !='2' and controlled_person !='3' and controlled_person != 'quit()':
               print("敲数字哇qwq")
               continue
          if controlled_person == 'quit()':
             break
          if controlled_person == str(1):
             # 显示当前鬼列表
             print("当前鬼列表：")
             for ghost_id, ghost_name in ghost_id_map.items():
                 print(f"  {ghost_id}: {ghost_name}")
                 
             maybe_input = input("谁被控了？ (可输入数字ID或名字) ")
             if maybe_input == 'quit()':
                 continue
                 
             maybe = get_ghost_name(maybe_input)
             if maybe is None:
                 continue
                 
             if maybe not in ghosts:
                print(f"无效！{maybe}不在游戏中或已被抓！")
             elif maybe in controlled_people.keys():
                 print(f"无效！{maybe}正处于被控状态！")
             elif maybe in invincible_:
                 print(f"无效！{maybe}正处于无敌时间！")    
             else:
                  # 显示当前人列表
                  print("当前人列表：")
                  for person_id, person_name in people_id_map.items():
                      print(f"  {person_id}: {person_name}")
                      
                  hero_input = input("谁控制的？ (可输入数字ID或名字) ")
                  if hero_input == 'quit()':
                      continue
                      
                  hero = get_person_name(hero_input)
                  if hero is None:
                      continue

                  print(f'{maybe}被控制啦！！！将在两分钟后解除控制！')
                  controller[hero] += 1
                  people[hero] += 1
                  timer_ = threading.Timer(120, timer,[maybe])  # 120秒 = 2分钟
                  timer_.start()
                  # 记录被控的人和计时器
                  controlled_people[maybe] = timer_
          if controlled_person == str(2):
              # 显示当前人列表
              print("当前人列表：")
              for person_id, person_name in people_id_map.items():
                  print(f"  {person_id}: {person_name}")
                  
              caught_person_input = input('\n谁被抓到了？ (可输入数字ID或名字) ')
              if caught_person_input == 'quit()':
                  continue
                  
              caught_person = get_person_name(caught_person_input)
              if caught_person is None:
                  continue
           
              # 显示当前鬼列表
              print("当前鬼列表：")
              for ghost_id, ghost_name in ghost_id_map.items():
                  print(f"  {ghost_id}: {ghost_name}")
                  
              the_ghost_input = input('谁抓到的？ (可输入数字ID或名字) ')
              if the_ghost_input == 'quit()':
                  continue
                  
              the_ghost = get_ghost_name(the_ghost_input)
              if the_ghost is None:
                  continue
                  
              if the_ghost in controlled_people:
                 print(f"\n无效！{the_ghost}处于被控制状态！")
                 continue
             
             print(f"\n{caught_person}在{str(datetime.datetime.now().time())}被抓到啦！")
    
             del people[caught_person]
             # 从人ID映射中移除
             for person_id, person_name in list(people_id_map.items()):
                 if person_name == caught_person:
                     del people_id_map[person_id]
                     break
                     
             ghosts[caught_person] = 0
             # 为新鬼分配ID
             new_ghost_id = len(ghost_id_map) + 1
             ghost_id_map[new_ghost_id] = caught_person
             
             ghosts[the_ghost] = ghosts[the_ghost] + 1
             highest_multiplier = highest_multiplier - 1
             if highest_multiplier <= 1:
                highest_multiplier = 1
          if controlled_person == str(3):
             two = input('1 投胎  2 小巧思 ')
             if two == str(2):
                 # 显示当前鬼列表
                 print("当前鬼列表：")
                 for ghost_id, ghost_name in ghost_id_map.items():
                     print(f"  {ghost_id}: {ghost_name}")
                     
                 that_ghost_input = input('谁要投胎？ (可输入数字ID或名字) ')
                 if that_ghost_input == 'quit()':
                      continue
                      
                 that_ghost = get_ghost_name(that_ghost_input)
                 if that_ghost is None:
                      continue
                      
                 del ghosts[that_ghost]
                 people[that_ghost] = 0
                 # 从鬼ID映射中移除
                 for ghost_id, ghost_name in list(ghost_id_map.items()):
                     if ghost_name == that_ghost:
                         del ghost_id_map[ghost_id]
                         break
                 # 为新人分配ID
                 new_person_id = len(people_id_map) + 1
                 people_id_map[new_person_id] = that_ghost
                 
             elif two == str(1):
                 # 显示当前鬼列表
                 print("当前鬼列表：")
                 for ghost_id, ghost_name in ghost_id_map.items():
                     print(f"  {ghost_id}: {ghost_name}")
                     
                 that_ghost_input = input('谁要投胎？ (可输入数字ID或名字) ')
                 if that_ghost_input == 'quit()':
                      continue
                      
                 that_ghost = get_ghost_name(that_ghost_input)
                 if that_ghost is None:
                      continue
                      
                 if ghosts[that_ghost] < 3:
                             print(f"\n{that_ghost}的战绩还不够哦")
                             continue
                 del ghosts[that_ghost]
                 people[that_ghost] = 0
                 # 从鬼ID映射中移除
                 for ghost_id, ghost_name in list(ghost_id_map.items()):
                     if ghost_name == that_ghost:
                         del ghost_id_map[ghost_id]
                         break
                 # 为新人分配ID
                 new_person_id = len(people_id_map) + 1
                 people_id_map[new_person_id] = that_ghost
                          
          print(f"\n\t当前的人：{list(people.keys())}")
          print(f"\t当前的鬼：{list(ghosts.keys())}")
          print(f"\t当前鬼的战绩：{list(ghosts.items())}")
          print(f"\t当前人的控鬼次数：{list(people.items())}")
          print(f"\t当前可用最大倍率：{highest_multiplier}")
    print('游戏结束！')
    print(f"恭喜{caught_person}同学成为本局的"耐抓王"！")
    the_king_of_ghosts_score = max(ghosts.values())
    the_king_of_ghosts = [key for key, value in ghosts.items() if value == the_king_of_ghosts_score]
    the_king_of_control_number = max(controller.values())
    the_king_of_control = [key for key,value in controller.items() if value == the_king_of_control_number ]
    print(f"恭喜{the_king_of_control}同学成为本局的"控鬼王"！")

    print(f"恭喜{the_king_of_ghosts}同学成为本局的"淘汰王"！")
    print(f"感谢参与debug QWQ...")    

#鬼转人操作：quit（） del ghosts(鬼名) people.append(鬼名)
set(people)
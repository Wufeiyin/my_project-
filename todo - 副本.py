import json

def create_todo_file():
    with open('todo.json','w',encoding ='utf-8') as file:
        data = {"_next_id": 1, "tasks": {}}
        json.dump(data, file, ensure_ascii=False, indent=4)

def delete_todos(todos, data):
    del_number = int(input('Enter the number of the to-do item to delete: '))
    while del_number != 0:
        # 检查要删除的任务是否存在
        if del_number not in todos:
            print(f"Error: Task {del_number} does not exist!")
            del_number = int(input('Enter the number of the to-do item to delete again: '))
            continue
        
        del todos[del_number]
        # 创建新字典来避免迭代时修改字典
        keys_to_update = [key for key in todos.keys() if key > del_number]
        for key in keys_to_update:
            todos[key-1] = todos[key]
            del todos[key]
        print(f"Updated tasks to be done: {todos}")
        
        # 删除后重新计算 _next_id（应该是最大的键 + 1）
        if todos:
            max_id = max(todos.keys())
            data["_next_id"] = max_id + 1
        else:
            data["_next_id"] = 1
        
        # 每次删除后立即保存到JSON
        data["tasks"] = todos
        with open('todo.json','w',encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        
        del_number = int(input('Enter the number of the to-do item to delete again, 0 for quit: '))
def load_todos():
    try:    
        with open('todo.json','r',encoding ='utf-8') as file:
            content = file.read().strip()
            if not content:
                # 文件为空，初始化
                create_todo_file()
                data = {"_next_id": 1, "tasks": {}}
            else:
                data = json.loads(content)
    except FileNotFoundError:
        create_todo_file()
        data = {"_next_id": 1, "tasks": {}}
    except json.JSONDecodeError:
        # JSON 格式无效，重新创建
        create_todo_file()
        data = {"_next_id": 1, "tasks": {}}
    
    # 提取任务和下一个ID
    todos = data.get("tasks", {})
    n = data.get("_next_id", 1)
    
    # 确保键为整数，并删除字符串键
    todos_fixed = {}
    for key in todos.keys():
        newkey = int(key)
        todos_fixed[newkey] = todos[key]
    todos = todos_fixed
    
    # 程序启动时显示当前待办
    print("=" * 50)
    print("📋 当前待办事项:")
    print("=" * 50)
    if todos:
        for key, value in todos.items():
            print(f"  {key}: {value}")
    else:
        print("  暂无待办事项")
    print("=" * 50 + "\n")
    
    input_todos(todos, n, data)
def input_todos(todos, n, data):
    choose = []
    while choose != '退出':
        choose = input('Is there anything to do? 1 for yes, 2 for no: ')
        if choose == '查看':
            print(f"Current tasks to be done: ")
            for key, value in todos.items():
                print(f"\t{key}:{value}")
            
            continue
        if choose == '1':
            print(f"Current tasks to be done: ")
            for key, value in todos.items():
                print(f"\t{key}:{value}")
            task = input('Enter the task(1 for Urgent 2 for Ordinary 3 for Not urgent): ')
            while task != '退出':
                # 根据优先级添加前缀
                if task and task[0] == '1':
                    task = '🔴 [紧急] ' + task[1:]
                elif task and task[0] == '2':
                    task = '🟡 [一般] ' + task[1:]
                elif task and task[0] == '3':
                    task = '🟢 [别急] ' + task[1:]
                
                todos[n] = task  
                n += 1
                print(f"Current tasks to be done:\n ")
                for key, value in todos.items():
                    print(f"\t{key}:{value}")
                task = input('\nEnter the task(1 for Urgent 2 for Ordinary 3 for Not urgent): ')

            # 保存todos和n的值到JSON
            data["tasks"] = todos
            data["_next_id"] = n
            with open('todo.json','w',encoding= 'utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent = 4)
            continue
        if choose == '2':
            print(f"Current tasks to be done: ")
            for key, value in todos.items():
                print(f"\t{key}:{value}")
            delete_todos(todos, data)
            continue

load_todos()
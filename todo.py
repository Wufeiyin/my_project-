import json
print("随时通过0返回上级和退出程序")
print("主菜单的2选项可以删除待办事项")
print("键入查看可以随时（并非）查看当前待办事项列表；番茄钟会响，请注意不要打扰别人")
pass
pass
pass
import threading
import time
from datetime import datetime
try:
    import winsound
    _HAS_WINSOUND = True
except Exception:
    _HAS_WINSOUND = False
n = 1
# 全局停止事件（守护线程会在主程序退出时自动结束）
_TIMER_STOP = threading.Event()
# 测试模式开关：True 用短时（便于测试），False 使用真实番茄钟 25/5 分钟
_TEST_MODE = False
# 保留区域高度（程序启动后在屏幕顶端保留若干行以供计时器写入）
_RESERVE_LINES = 12
# header 到当前游标的行偏移（在 load_todos 中计算并赋值），用于精确移动光标到 header 行
_HEADER_MOVE_UP = None
# 计时器是否已启动（避免重复启动多个线程导致重复响铃）
_TIMER_STARTED = False

def create_todo_file():
    with open('todo.json','w',encoding ='utf-8') as file:
        data = {"_next_id": 1, "tasks": {}}
        json.dump(data, file, ensure_ascii=False, indent=4)

def _timer_worker():
    """后台计时器线程：实时输出当前时间和交替的 25/5 分钟倒计时。

    说明：不使用外部库，使用 winsound（Windows）或系统提示音作为结束提示。
    计时信息会以回车覆盖当前行显示，可能与交互式输入同时出现时有轻微重叠，
    这是终端输出的正常行为。
    """
    if _TEST_MODE:
        phases = [("工作", 10), ("休息", 5)]
    else:
        phases = [("工作", 25 * 60), ("休息", 5 * 60)]
    idx = 0
    use_ansi = True
    # 简单检测：如果 stdout 是交互终端，尝试使用 ANSI 控制；否则退回到普通打印
    try:
        import sys
        use_ansi = sys.stdout.isatty()
    except Exception:
        use_ansi = False
    try:
        while not _TIMER_STOP.is_set():
            name, total = phases[idx % 2]
            remaining = total
            while remaining >= 0 and not _TIMER_STOP.is_set():
                now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                m, s = divmod(remaining, 60)
                timer_text = f"{now} 计时[{name}] {m:02d}:{s:02d}"
                if use_ansi:
                    # 保存光标，向上移动到 header 行并在固定列写入 timer_text，然后恢复光标
                    # 使用 load_todos 计算的精确偏移（优先），否则回退到基于保留区的估算
                    move_up = _HEADER_MOVE_UP if _HEADER_MOVE_UP is not None else (_RESERVE_LINES - 1)
                    col = 50
                    print('\x1b[s', end='', flush=True)            # 保存光标位置
                    print(f'\x1b[{move_up}A', end='', flush=True)  # 向上移动到 header 行
                    # 移动到固定列并清除该区域后写入计时文本
                    print(f'\x1b[{col}G', end='', flush=True)      # 移动到指定列
                    print(' ' * 70, end='', flush=True)            # 清除计时区域
                    print(f'\x1b[{col}G' + timer_text, end='', flush=True)
                    print('\x1b[u', end='', flush=True)            # 恢复光标位置
                else:
                    # 退回到原有的单行覆盖（可能滚动）
                    print('\r' + ' ' * 120, end='', flush=True)
                    print('\r📋 当前待办事项: ' + timer_text, end='', flush=True)
                time.sleep(1)
                remaining -= 1
            if _TIMER_STOP.is_set():
                break
            # 结束时发声提示
            if _HAS_WINSOUND:
                try:
                    winsound.Beep(1000, 500)
                except Exception:
                    print('\a', end='', flush=True)
            else:
                print('\a', end='', flush=True)
            idx += 1
    finally:
        # 退出时清除行，避免残留
        if use_ansi:
            # 清除 header 区域的计时部分（固定列范围）
            print('\x1b[s', end='', flush=True)
            move_up = _HEADER_MOVE_UP if _HEADER_MOVE_UP is not None else (_RESERVE_LINES - 1)
            col = 50
            print(f'\x1b[{move_up}A', end='', flush=True)
            print(f'\x1b[{col}G' + ' ' * 70, end='', flush=True)
            print('\x1b[u', end='', flush=True)
        else:
            print('\r' + ' ' * 120 + '\r', end='', flush=True)

def _start_timer_thread():
    global _TIMER_STARTED
    if _TIMER_STARTED:
        return None
    _TIMER_STARTED = True
    t = threading.Thread(target=_timer_worker, daemon=True)
    t.start()
    return t

def delete_todos(todos, data):
    global n
    while True:
        try:
            del_number = int(input('Enter the number of the to-do item to delete: '))
            break
        except ValueError:
            print("请输入有效的数字qwq（输入0返回）")
    while del_number != 0:
        # 检查要删除的任务是否存在
        if del_number not in todos:
            print(f"Error: Task {del_number} does not exist!")
            while True:
                try:
                    del_number = int(input('Enter the number of the to-do item to delete again: '))
                    break
                except ValueError:
                    print("请输入有效的数字qwq（输入0返回）")
            continue
        
        del todos[del_number]
        # 创建新字典来避免迭代时修改字典
        keys_to_update = [key for key in todos.keys() if key > del_number]
        for key in keys_to_update:
            todos[key-1] = todos[key]
            del todos[key]
        print(f"Updated tasks to be done: ")
        print("=" * 50)
        print("📋 当前待办事项:")
        print("=" * 50)
        if todos:
            for key, value in todos.items():
                 print(f"  {key}: {value}")
        else:
            print("  暂无待办事项")
        print("=" * 50 + "\n")
        
        # 删除后重新计算 _next_id（应该是最大的键 + 1）
        if todos:
            max_id = max(todos.keys())
            data["_next_id"] = max_id + 1
            n = data["_next_id"]
        else:
            data["_next_id"] = 1
        
        # 每次删除后立即保存到JSON
        data["tasks"] = todos
        with open('todo.json','w',encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        
        while True:
            try:
                del_number = int(input('Enter the number of the to-do item to delete again, 0 for quit: '))
                break
            except ValueError:
                print("请输入有效的数字（输入0返回）")
def load_todos():
    global n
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
    # 计算 header 到当前光标的精确行偏移，并保留顶部区域（包含 header 的 3 行 + 任务行）
    global _RESERVE_LINES, _HEADER_MOVE_UP
    printed_lines = 3 + max(0, len(todos))
    _RESERVE_LINES = max(_RESERVE_LINES, printed_lines + 2)
    # 当前光标在顶部保留区底部，header 行距离当前光标的行数为 (_RESERVE_LINES - printed_lines)
    _HEADER_MOVE_UP = (_RESERVE_LINES - printed_lines)
    # 填充空行直到保留区完整，防止后续输出导致顶部区域被滚动
    for _ in range(_RESERVE_LINES - printed_lines):
        print()
    print("=" * 50 + "\n")
    # 启动计时器线程（守护线程，不阻塞主流程）
    _start_timer_thread()
    input_todos(todos,data)
def input_todos(todos,data):
    global n
    choose = []
    while choose != '0':
        choose = input('Is there anything to do? 1 for yes, 2 for no: ')
        if choose not in ['查看','1','2','3','0']:
            print("\tInvalid input, please input 1,2,3 of 查看\n\t别急。 。 。")
            continue
        if choose == '查看':
            print("=" * 50)
            print("📋 当前待办事项:")
            print("=" * 50)
            if todos:
                for key, value in todos.items():
                    print(f"  {key}: {value}")
            else:
                print("  暂无待办事项")
            print("=" * 50 + "\n")
            
            continue
        if choose == '1':
            print(f"Current tasks to be done: ")
            for key, value in todos.items():
                print(f"\t{key}:{value}")
            task = input('Enter the task(start with 1 for Urgent 2 for Ordinary 3 for Not urgent): ')
            while task != '0':
                if task == '查看':
                    print("=" * 50)
                    print("📋 当前待办事项:")
                    print("=" * 50)
                    if todos:
                        for key, value in todos.items():
                            print(f"  {key}: {value}")
                    else:
                        print("  暂无待办事项")
                    print("="*50+"\n")
                    task = input('Enter the task(start with 1 for Urgent 2 for Ordinary 3 for Not urgent): ')
                    continue
          
                # 根据优先级添加前缀
                if task and task[0] == '1':
                    task = '🔴 [紧急] ' + task[1:]
                elif task and task[0] == '2':
                    task = '🟡 [一般] ' + task[1:]
                elif task and task[0] == '3':
                    task = '🟢 [别急] ' + task[1:]
                
                todos[n] = task  
                n += 1
                data["tasks"] = todos
                data["_next_id"] = n
                with open('todo.json','w',encoding= 'utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent = 4)
                print(f"Current tasks to be done:\n ")
                for key, value in todos.items():
                    print(f"\t{key}:{value}")
                task = input('\nEnter the task(start with 1 for Urgent 2 for Ordinary 3 for Not urgent): ')
                continue

            # 保存todos和n的值到JSON
            
        if choose == '2':
            print(f"Current tasks to be done: ")
            for key, value in todos.items():
                print(f"\t{key}:{value}")
            delete_todos(todos, data)
            continue

load_todos()
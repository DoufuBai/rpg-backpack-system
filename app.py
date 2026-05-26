import json
def clean_data(target_key):
    target_key = target_key.strip()
    target_key = target_key.lower()
    target_key = target_key.replace("/","_")
    while "__"  in target_key:
        target_key = target_key.replace("__","_")
    return target_key

def clean_tags(text):
    text = clean_data(text)
    tags = text.split(",")
    new_tags = []
    for i in tags:
        new_tags.append(i.strip())
    return new_tags
    
items = []

def save_json():
    file = open("item.json","w",encoding = "utf-8")
    json.dump(items,file,ensure_ascii=False)
    file.close()

def read_json():
    try:
        file = open("item.json","r",encoding="utf-8")
        data = json.load(file)
        file.close()
        return data
    except:
        return []



def add_item():
    name = clean_data(input("请输入物品名字"))
    item_type = clean_data(input("请输入物品类型"))
    tag = clean_tags(input("请输入物品标签"))
    score = float(input("请输入物品稀有度"))
    num = int(input("请输入物品数量"))
    item = {
        "物品名字":name,
        "物品数量":num,
        "物品类型":item_type,
        "物品标签":tag,
        "物品稀有度":score
    }
    items.append(item)

def delete_item():
    name = clean_data(input("想要丢弃的物品名字"))
    for i in items:
        if name == i["物品名字"]:
            while True:
                answer = clean_data(input("是否确定丢弃该物品？ yes/no"))
                if answer == "yes":
                    items.remove(i)
                    return True
                elif answer == "no":
                    return False
                else:
                    print("无效选项，请重新输入")
                    continue                   
    return None
        
def show_item(target_key):
    for i in target_key:
        print(i["物品名字"],i["物品类型"],i["物品稀有度"],i["物品标签"],i["物品数量"])

def search_item(target_key):
    a = []
    for i in items:
        if target_key in i["物品名字"]:
            a.append(i)
    return a
    

def check_empty(target_key):
    if  len(target_key)==0:
        return True
    else:
        return False



def show_menu():
    print("1.添加物品")
    print("2.查看背包")
    print("3.搜索物品")
    print("4.丢弃物品")
    print("5.保存背包")
    print("6.退出系统")

items = read_json()

while True:
    show_menu()
    try:
        choice = int(input("请输入选项"))
    except:
        print("请输入数字选项")
        continue
    if choice== 1:
        add_item()
        save_json()
        print("成功添加物品")
    elif choice ==2:
        result = check_empty(items)
        if result == True:
            print("暂无物品，请添加后查看")
        else:
            show_item(items)
    elif choice == 3:
        name = clean_data(input("请输入想要搜索的物品"))
        result = check_empty(items)
        if result == True:
            print("暂无物品，请添加后查看")
        else:
            result = search_item(name)
            if len(result)>0:
                show_item(result)
            else:
                print("没找到该物品") 
    elif choice ==4:
        result = delete_item()
        if result is None:
            print("未找到该物品")
            continue
        elif result == True:
            save_json()
            print("丢弃成功")
            continue
        elif result == False:
            print("已取消丢弃")
            continue
    elif choice ==5:
        save_json()
    elif choice == 6:
        print("成功退出系统")
        save_json()
        break
    else:
        print("无效选项，请继续")
        continue
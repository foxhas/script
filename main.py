import baokemeny
import skills
import random

from baokemeny import baokemeny1
from baokemeny import baokemeny2

import baokemeny
import skills
import random

from baokemeny import baokemeny1
from baokemeny import baokemeny2

def zhaaoyu():
    print("你遇到了")
#游戏界面

def jiemian():
    print("________________________")
    print("|1.捕捉野怪                          |")

    num=input("请输入任意键继续:")
    if num==1:
        jiemian()
    else:
        print("输入错误，请重新输入")

def fight(baokemeny1, baokemeny2):
    print("\n")
    print("------------------对战-----------------")
    print(baokemeny1.name, '血量', baokemeny1.xueliang, "----vs----", baokemeny2.name, '血量', baokemeny2.xueliang)
    print("\n")
    print('1', baokemeny1.skill1, "   ", '2', baokemeny1.skill2)
    print('3', baokemeny1.skill3, "   ", '4', baokemeny1.skill4)
    print("\n")
    print("--------------------------------------")

    while baokemeny1.xueliang > 0 and baokemeny2.xueliang > 0:
        # 玩家选择技能
        choice = input("请选择一个技能 (1-4): ")
        if choice == '1':
            baokemeny1.use_skill(baokemeny1.skill1, baokemeny2)
        elif choice == '2':
            baokemeny1.use_skill(baokemeny1.skill2, baokemeny2)
        elif choice == '3':
            baokemeny1.use_skill(baokemeny1.skill3, baokemeny2)
        elif choice == '4':
            baokemeny1.use_skill(baokemeny1.skill4, baokemeny2)
        else:
            print("无效的选择，请重新选择。")
            continue

        # 检查对手是否被击败
        if baokemeny2.xueliang <= 0:
            print(f"{baokemeny2.name} 被击败了！")
            break

        # 对手随机选择技能
        opponent_choice = random.choice([baokemeny2.skill1, baokemeny2.skill2, baokemeny2.skill3, baokemeny2.skill4])
        baokemeny2.use_skill(opponent_choice, baokemeny1)

        # 检查玩家是否被击败
        if baokemeny1.xueliang <= 0:
            print(f"{baokemeny1.name} 被击败了！")
            break

        # 打印当前状态
        print("\n")
        print(baokemeny1.name, '血量', baokemeny1.xueliang, "----vs----", baokemeny2.name, '血量', baokemeny2.xueliang)
        print('1', baokemeny1.skill1, "   ", '2', baokemeny1.skill2)
        print('3', baokemeny1.skill3, "   ", '4', baokemeny1.skill4)
        print("\n")
        
fight(baokemeny1,baokemeny2)


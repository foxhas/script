
import random

class baokemeny:
    def __init__(self, name, xueliang, skill1, skill2, skill3, skill4):
        self.name = name
        self.xueliang = xueliang
        self.skill1 = skill1
        self.skill2 = skill2
        self.skill3 = skill3
        self.skill4 = skill4

    def use_skill(self, skill, target):
        # 这里可以定义每个技能的效果
        if skill == self.skill1:
            damage = random.randint(10, 20)
            target.xueliang -= damage
            print(f"{self.name} 使用了 {skill}，{target.name} 受到了 {damage} 点伤害！")
        elif skill == self.skill2:
            damage = random.randint(15, 25)
            target.xueliang -= damage
            print(f"{self.name} 使用了 {skill}，{target.name} 受到了 {damage} 点伤害！")
        elif skill == self.skill3:
            damage = random.randint(20, 30)
            target.xueliang -= damage
            print(f"{self.name} 使用了 {skill}，{target.name} 受到了 {damage} 点伤害！")
        elif skill == self.skill4:
            damage = random.randint(25, 35)
            target.xueliang -= damage
            print(f"{self.name} 使用了 {skill}，{target.name} 受到了 {damage} 点伤害！")
        else:
            print("无效的技能！")


baokemeny1=baokemeny('蚊子精',100,'普通攻击','吸血','飞行攻击','普通攻击')
baokemeny2=baokemeny('毛甲怪',100,'普通攻击','铁毛','毛刺攻击','普通攻击')
baokemeny3=baokemeny('中剑侠',100,'普通攻击','中剑连打','中剑刺','普通攻击')
baokemeny4=baokemeny('建华兽',100,'普通攻击','敲咪咪','建华大暴扣','普通攻击')
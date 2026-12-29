"""
this is document string ,
it's a description of this file
"""
from sys import flags

# 字面量 就是直接写在代码中的具体值
"""
# 字面量示例
'张三' "李四"
18
18.8
"""

# 变量
'''name = "张三"
age = 18
weight = 65.9
print(name,age,weight)
'''

# 常量 没有专属的常量 约定俗成的大写是常量
'''PI = 3.14
MAX_WEIGHT = 80
MIN_WEIGHT = 50
'''

# 注释
# 这是一个单行注释
''' 也可以是双引号、三引号
这是
多行
注释
'''
# 一下是文档字符注释 写在python文件的最上面
#coding=utf-8

# 数据类型
'''
print(type('张三'))          <class 'str'>
print(type(12))             <class 'int'>
print(type(12.0))           <class 'float'>
print(type(True))           <class 'bool'>
print(type([1,2,3]))        <class 'list'>
'''
# 整型
'''age = 18
temp = -16
socre = 0
# 当一个整数很大时，可以从右往左每三位数添加一个下划线，让数字更易读
salary = 300_000
house_price = 30_000_000
people_numbers = 1_400_000_000
print(salary)
print(house_price)
print(people_numbers)'''
# 浮点型
'''weight = 65.5
# 科学计数法
speed_of_sound = 3.4e+2
people_count = 1.4e9
distance_sun_earth = 1.496E8
print(speed_of_sound)
print(people_count)
print(distance_sun_earth)
one_ml = 1e-3
one_mg = 1E-3
print(one_ml)
print(one_mg)'''
# 字符串
# message1 = 'welcome to shanxi'
# message2 = "welcome to shanxi"
# 以上两种不能直接换行，以下两种可以直接换行
# message3 = '''welcome to shanxi'''
# message4 = """welcome to shanxi"""

# 字符串的格式化输出
'''name = 'zhangsan'
age = 19
weight = 65.5
gender = 'male'
info = f"my name is {name} and i am {age} years old , i am a {gender} ,my weight is {weight}"
print(info)'''

# 数据类型转换
'''age = input("please input your age:")
print(type(int(age)),float(age))
'''
# 算术运算符
# + 加
# - 减
# * 乘
# / 除
# // 取整
# % 取余
# ** 乘方

# 赋值运算符
# a += b ~ a = a + b
# a -= b ~ a = a - b
# a *= b ~ a = a * b
# a /= b ~ a = a / b
# a //= b ~ a = a // b
# a %= b ~ a = a % b
# a **= b ~ a = a ** b

# 比较运算符
# >
# <
# >=
# <=
# ==
# !=

# 逻辑运算符
# and   逻辑与
# or    逻辑或
# not   逻辑非

# 进制转换
# 2进制
# num1 = 0b1011
# 8进制
# num2 = 0o1023
# 16进制
# num3 = 0x1CF
# 10进制
# num4 = 18

# 十进制转为其他进制
# 十进制转二进制
# print(bin(num4))
# 十进制转八进制
# print(oct(num4))
# 十进制转十六进制
# print(hex(num4))

# 其他进制转为十进制
'''print(int(0xfff))
print(int(0o777))
print(int(0b1011))'''

# 流程控制
# if
'''age = 19
if age > 18:
    print("you are a adult!!")'''
# if-else
'''age = 16
if age > 18:
    print("you are a adult!!")
else:
    print("you are a teenageer")'''
# if-elif-else
'''score = input('please input your score:')
score_num = int(score)
if score_num >= 80:
    print("you are excellent")
elif score_num >= 60:
    print("you are good")
else:
    print("you are fail")'''
# 嵌套的小练习
'''
1. 参赛者年龄必须是：18-45岁之间
2. 参赛前必须提交体检报告，否则不能参扫
3. 比赛结束后，根据不同会员等级，领取不同的礼物
'''
'''age = int(input('please input your age :'))
has_report = input('are you submit your medical examination report?')
level = int(input('please input your vip level :'))
if 18 <= age <= 45:
    print('你的年龄符合参赛标准！')
    if has_report == 'yes':
        print('您已提交体检报告，祝您赛出好成绩！！')
        if level == 1:
            print('恭喜您获得纪念T恤一件！！')
        elif level == 2:
            print('恭喜您获得Nike跑鞋一双')
        else:
            print('恭喜您获得Airpods max一台')
    else:
        print('请提交您的提交报告，未提交者无法参与比赛')
else:
    print('您的年龄不符合要求')'''

# 循环
# while
'''i = 0
while i < 10 :
    print(i)
    i += 1'''
# while循环小练习
'''print("你现在身处密室，必须回答正确问题之后，才能逃出密室！！")
question = "你是什么人？"
anwser = "你的心上人"
guess = ''
while guess != anwser:
    guess = input("请输入你的答案：")
    if guess == anwser:
        print('恭喜你答对了！')
        break'''
# for
'''for i in range(10):
    print(i)
    i += 1'''
# for循环小练习
# 加密
'''plaintext = '你是谁'
ciphertext = ''
for i in plaintext:
    cipher = ord(i) + 1
    ciphertext += chr(cipher)
print(ciphertext)'''
# 解密
'''ciphertext = '佡昰谂'
plaintext = ''
for i in ciphertext:
    plain = ord(i) - 1
    plaintext += chr(plain)
print(plaintext)'''

# 循环小练习
# for循环版99乘法表
'''for i in range(1,10):
    for j in range(1,i+1):
        print(f"{j} * {i} = {i * j}\t",end='')
    print()'''
# while循环版99乘法表
'''i = 1
while i < 10:
    j = 1
    while j <= i:
        print(f"{j} * {i} = {i * j}\t",end='')
        j += 1
    print()
    i += 1'''


# 流程控制综合小案例
'''
答题闯关
一共三个关卡，每个关卡一个题目，答对进入下一关，都答对则挑战成功
1. 答错可以重试，每题三次机会，三次均答错，则挑战失败，游戏结束
2. 如果用户输入为空，提示重新作答，且不浪费答题机会
3. 如果用户输入q则退出游戏
'''
questions = ['你是谁','你从哪里来','你到哪里去']
answers = ['唐三藏','自东土大唐而来','去往西天拜佛求经']
flag = True
'''for i in range(3):
    print(questions[i])
    for j in range(3):
        guess = input("请输入你的答案")
        if guess == answers[i]:
            break
        else :
            if j == 2:
                flag = False
                print("机会用完啦！")
            else:
                print(f'答错了，还有{2 - j}次机会')
            continue
    if flag:
        continue
    else:
        print("挑战失败！！")
        break
if flag:
    print("恭喜您挑战成功！！！")'''

i = 1
while i <= 3:
    j = 1
    print(questions[i - 1])
    while j <= 3:
        guess = input("请输入你的答案：")
        if guess == answers[i - 1]:
            break
        else:
            if j == 3:
                print("机会用完了！")
                flag = False
                break
            else:
                print(f'答错了，还有{3 - j}次机会')
                j += 1
                continue
    if flag:
        i += 1
        continue
    else:
        print("挑战失败")
        break
if flag:
    print("挑战成功！！")
# 函数的基本使用
'''def welcome():
    print("welcome to shanxi")
    print("a province full of noodles")

welcome()'''

# 函数中参数的使用
'''def order(num,dish):
    print(f"你点了{num}份{dish}")

order(1,'西红柿炒蛋')'''

# 位置参数 根据形参的出现位置，把实参一次传递给形参
'''def info(name,age,gender,weight,height):
    print(f'我叫{name},我今年{age}岁，我是{gender}生，我的体重是{weight}，我的身高是{height}')
info('马中豪',29,'男',65.5,173)'''

# 关键字参数 可以在任意位置、任意顺序写实参，如果和位置参数混用，则位置参数需要在关键字参数之前
'''def info(name, age, gender):
    print(f"我叫{name},年龄{age}岁，{gender}生")

info(gender='男', name='zhangsan', age=18)
'''

# 限制传递参数的方式
# 规则：/只能用位置参数，* 之后只能用关键字参数,而这中间可以任意使用二者之一
'''def info(name,/,gender,*,age,height):
    print(f'我叫{name},年龄{age}岁，{gender}生,身高{height}cm')

info('张三','男',height=173,age=18)'''

# 参数默认值
'''def info(name,msg='hello'):
    print(f"i am {name},{msg}")
info('hank','welcome to shanxi')'''


# 可变位置参数
# 形参前加*，可以接收任意数量的位置参数，并打包成一个元组
'''def test1(*args):
    for i in args:
        print(i)


test1(1, 2, 3, 4, 5)'''


# 可变关键字参数
# 形参前加**，可以接收任意数量的关键字参数，并打包成一个字典
'''def test2(**args):
    print(args)


test2(name='zhangsan', age=17, gender='male')'''

# 可变位置参数和可变关键字参数可以同时使用，但是必须写可变位置参数

# 特殊的字面量-None
'''# None是一个特殊的字面量，表示空值、无值、无意义
# None的类型是NoneType
# None转为boolean值是False
# None不能参与数学运算，也不能和字符串拼接
# 不给函数设置返回值时，函数默认返回None
'''

# 函数的嵌套
'''def speak(msg):
    print(msg,end='')


def info(name,msg):
    print(f"my name is {name}")
    speak(msg)
info('hank','hello')'''

# 函数的递归 函数自己调用自己
# 练习递归 求阶乘
'''def factorial(num):
    if num == 1:
        return 1
    else:
        return factorial(num - 1) * num


print(factorial(10))'''

# 函数的说明文档
'''def add(a,b):
    """
    计算两个数相加的结果
    :param a: 第一个参数
    :param b: 第二个参数
    :return: a + b
    """
    return a + b

add(1,3)'''

# 函数综合案例
# 完成健身挑战赛程序
'''def sum(count,daily_count):
    return count + daily_count

def avg(days,count):
    return count / days


count = 0
print(f"【仰卧起坐】【7天】挑战赛(请输入每天的数量)：")
for i in range(7):
    print(f"第{i + 1}天：",end='')
    num = input()
    count = sum(count,int(num))
print(f"【仰卧起坐】【7天】挑战赛总结：")
print(f"总数：{count},平均值：{avg(7,count)}")
print("恭喜你挑战成功！！")
'''
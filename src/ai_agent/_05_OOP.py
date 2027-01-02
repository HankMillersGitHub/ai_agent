'''
高阶函数相关知识
'''
from functools import reduce
from traceback import print_tb

# ## 重新认识函数
# ~~ 在python中 函数也是对象 如下
'''
a = 1               # int类的实例对象
b = '1'             # str类的实例对象
c = [1,2,3]         # list类的实例对象
def d():            # function类的实例对象
    print('111')
'''

# ~~ 函数可以动态的添加属性
'''
def e():
    print('this is e')
e.desc = 'this is a test function'
e.version = 1.0
'''

# ~~ 函数可以赋值给变量
'''
def a():
    print('hello')
b = a
b()'''

# ~~ 可变参数 vs 不可变参数
'''# !! 不可变参数
a = 666
def b(data):
    print('dat修改前：',data,id(data))
    data = 777
    print('daa修改后：',data,id(data))
print('函数调用前:',a,id(a))
b(a)
print('函数调用后:',a,id(a))
# !! 可变参数
c = [1,2,3]
def d(data):
    print('dat修改前：',data,id(data))
    data[1] = 777
    print('daa修改后：',data,id(data))
print('函数调用前:',c,id(c))
d(c)
print('函数调用后:',c,id(c))'''

# ~~ 函数作为参数
'''def welcome():
    print('welcome to China')
def a(f):
    print("a被调用了")
    f()
a(welcome)'''


# ## 多返回值 参数的打包与解包
# ~~ 函数可以有多个返回值
'''def a(x,y):
    res1 = x + y
    res2 = x - y
    return res1,res2


print(a(10, 20))
'''

# ~~ 参数的打包与解包
# $$ 1. 打包接收参数
'''# *args 打包形成一个元组
# **kwargs 打包形成一个字典
def a(*args,**kwargs):
    print(args)
    print(kwargs)
a(1,2,3,name='zhangsan',age=18)'''
# $$ 2. 解包传递参数
'''tuple1 = (1,2,3)
dict1 = {'name':'zhangsan','age':18}
def a(x,y,z,name,age):
    print(x,y,z)
    print(name,age)
a(*tuple1,**dict1)'''
# $$ 3. 打包接收和解包传递一起使用
'''tuple1 = (1,2,3)
dict1 = {'name':'zhangsan','age':18}
def a(*args,**kwargs):
    print(args)
    print(kwargs)
a(*tuple1,**dict1)'''


# ## 高阶函数 当一个函数的参数或返回值是函数时，这个函数就是高阶函数
'''# !! 高阶函数是闭包、装饰器的基础
def info(msg):
    return '[info]: ' + msg
def warn(msg):
    return '[warning]: ' + msg
def error(msg):
    return '[error]: ' + msg
def log(func,text):
    print(func(text))
log(info,'高阶函数实例')
log(warn,'警告！警告！')
log(error,'系统出现错误！！')'''


# ## 条件表达式
'''# !! 就是其他语言中的三元表达式，语法为：值1 if 条件 else 值2
rain = True
print('在家吃' if rain else '出去吃')'''


# ## 匿名函数
'''# !! 语法为 lambda 参数 : 表达式
# 两个参数的匿名函数
add1 = lambda x,y:x + y
add2 = lambda x: x + x
add3 = lambda : "这是一个无参lambda"
print(add1(1, 2))
print(add2(1))
print(add3())

# $$ 匿名函数只能写一行，并且不能写流程控制，冒号右边必须是表达式，且只有一个，表达式结果自动作为返回值
# 小练习1：返回两个数的最大值
res = lambda x,y:x if x > y else y
print(res(1, 2))
# 小练习2：判断数字是否为偶数
res1 = lambda x:True if x % 2 == 0 else False
print(res1(3))
# 小练习3：将给定list按照字符长度排序
list1 = ['111','222222','22222','33333333']
res = lambda a:sorted(a)
print(res(list1))
# 小练习4：使用匿名函数实现计算效果
def calculater(func,a,b):
    print(func(a,b))
calculater((lambda x,y: x + y),1,2)'''


# ## map函数 映射
'''# !! 语法 map(操作函数，可迭代对象)
print(list(map(lambda x: x * 2, [1, 2, 3, 4])))
print(list(map(lambda x:x.upper(),['java','python','javascript'])))
print(list(map(lambda x : str(x),[11,2,3,4])))
def double(x):
    return x * 2
print(list(map(double,[1, 2, 3, 4])))'''


# ## filter函数 过滤器
'''# !! 语法：filter(操作函数,可迭代对象)
# 筛选数值
print(list(filter(lambda x: x > 10, [10, 20, 30, 40])))
# 筛选成年人
persons = [
    {'name':'张三', 'age':15, 'gender':'男'},
    {'name':'李四', 'age':16, 'gender':'女'},
    {'name':'王五', 'age':17, 'gender':'男'},
    {'name':'李华', 'age':18, 'gender':'女'},
    {'name':'赵六', 'age':19, 'gender':'女'},
    {'name':'孙七', 'age':20, 'gender':'男'}
]
print(list(filter(lambda x: x['age'] > 18, persons)))
# 过滤非法字符
names = ['张三', '', '李四', None, '王五']
print(list(filter(lambda n: n, names)))'''


# ## sorted函数 排序器
'''# !! 语法：sorted(可迭代对象,key=xxx,reverse=xxx)
# 数字排序
list1 = [5,6,8,7,4,9,1,3,2]
print(sorted(list1,reverse=False))
# 按照字符串长度排序
list2 = ['11','131243','12341','2541234','1465276473']
print(sorted(list2))
# 按照字典中的某个字段进行排序
persons = [
    {'name':'张三', 'age':15, 'gender':'男'},
    {'name':'李四', 'age':17, 'gender':'女'},
    {'name':'王五', 'age':19, 'gender':'男'},
    {'name':'李华', 'age':20, 'gender':'女'},
    {'name':'赵六', 'age':18, 'gender':'女'},
    {'name':'孙七', 'age':16, 'gender':'男'}
]
print(sorted(persons, key=lambda p: p['age']))'''


# ## reduce函数 合并 依次相加 初始值如果省略则，默认为空或0
'''# !! 语法：reduce(合并函数，可迭代对象，初始值)
# 数值统计
list1 = [1,2,3,4]
print(reduce((lambda a, b: a + b), list1, 10))
# 字符串拼接
str_list = ['hello','my','name','is','hank']
print(reduce((lambda a, b: a + b), str_list, ''))'''


# ## 列表推导式
# !! 语法： [表达式 for 变量 in 可迭代对象]
list1 = [1,2,3]
# 使用map函数
print(list(map(lambda x:x * 2,list1)))
# 使用for循环加append
list2 = []
for i in list1:
    list2.append(i * 2)
print(list2)
# 使用列表推导式
print([n * 2 for n in list1])
# 有条件的列表推导式
print([n * 2 for n in list1 if n > 1])

# 使用列表推导式将两个列表集合为字典
names = ['张三','李四','王五','赵六']
grades = [10,20,30,40]
result = {names[i]:grades[i] for i in range(len(names))}
print(result)

# 集合推导式
names = ['张三','李四','王五','赵六']
result = {n + '!' for n in names}
print(result)

# @@ 生成器(元组推导式)
names = ['张三','李四','王五','赵六']
result = (n + '!' for n in names)
print(result)
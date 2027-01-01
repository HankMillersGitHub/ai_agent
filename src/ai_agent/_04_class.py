'''

'''
from ctypes.wintypes import WORD
from datetime import datetime
from time import sleep

from prompt_toolkit.shortcuts import print_container

# ## 类
'''# 定义类
class Person:
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender
    # 类内部的方法叫做这个类的自定义方法
    def speak(self,msg):
        print(f'my name is {self.name},{msg}')

# 创建Person类的实例
p1 = Person('zhangsan',18,'male')
p2 = Person('lisi',19,'famale')

# 查看实例身上的某个属性值
print(p1.name)

# 查看实例身上所有的属性
print(p1.__dict__)

# 给实例增加属性
p1.hobby = ['抽烟','喝酒','烫头']

# 调用类的自定义方法
p2.speak('hello')'''

# ## 类属性
'''class Person:
    # 定义在类里面，初始化方法外面的叫做类属性，被所有的实例共享
    max_age = 80
    def __init__(self,name,age):
        self.name = name
        if age > self.max_age:
            print('超出最大年龄，已将年龄设置为最大年龄')
            self.age = 80
        else:
            self.age = age

p1 = Person('zhangsan',81)'''

# ## 类方法
'''class Person:
    planet = 'earth'
    def __int__(self,name,age):
        self.name = name
        self.age = age
    # 实例方法
    def speak(self,msg):
        print(f"my name is {self.name},{msg}")
    # 被@classmethod修饰过的方法，就叫做类方法
    @classmethod
    def change_planet(cls,value):
        cls.planet = value
    # 被@staticmethod修饰过的方法叫做静态方法 因为参数没有self或者cls 所以内部不会访问任何类和实例相关的内容
    @staticmethod
    def search_year(year):
        current_year = datetime.now().year
        age = current_year - year
        print(f"您的年龄是：{age}")
# 一般使用类来调用静态方法，不建议使用实例调用静态方法
Person.search_year(1998)'''

# ## 继承
'''class Person:
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender
    def speak(self,msg):
        print(f'my name is {self.name},{msg}')
class Student(Person):
    def __int__(self,name,age,gender,stu_id,grade):
        # 第一种方式调用父类的初始化方法，来实现属性的继承
        super().__int__(name,age,gender)
        # 第二种方式
        # Person.__init__(name,age,gender)
        # 不论使用那种方式，子类自己独有的属性都必须自己初始化
        self.stu_id = stu_id
        self.grade = grade
    def study(self):
        print(f'my name is {self.name},我是{self.grade}年纪第一')

s1 = Student('zhangsan',18,'male','1001','一')
s1.study()
'''

# ## 方法重写
'''# ~~ 在子类中重新定义父类的方法即可覆盖 即为重写
class Person:
    def __init__(self,name):
        self.name = name
    def speak(self,msg):
        print(f'my name is {self.name},{msg}')

class Student(Person):
    def __init__(self,name,age):
        super().__init__(name)
        self.age = age
    def speak(self,msg):
        print(f"this is son method {self.name},{msg}")
'''
# ## 关于类的两个常用方法
'''class Person:
    def __init__(self,name):
        self.name = name
class Student(Person):
    def __init__(self,name,age):
        super().__init__(name)
        self.age = age

# ~~ isinstance(instance,Class) 判断某个对象是否是指定类或其子类的实例
p1 = Person('zhangsan')
s1 = Student('lisi',18)
print(isinstance(p1,Person))
print(isinstance(s1,Person))
print(isinstance(p1,Student))
print(isinstance(s1,Student))
# ~~ issubclass(Class1,Class2) 判断类1是否是类2的子类
print(issubclass(Person, Student))
print(issubclass(Student, Person))'''

# ## 多重继承
'''class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def speak(self,msg):
        print(f"my name is {self.name},{msg}")
class Worker:
    def __init__(self,address):
        self.address = address
    def do_work(self):
        print(f'my work place is {self.address}')
class Student(Person,Worker):
    def __init__(self,name,age,address,gender):
        Person.__init__(self,name,age)
        Worker.__init__(self,address)
        self.gender = gender
    def study(self):
        print(f'my major is study!!')
s1 = Student('zhangsan',18,'北京海淀五道口','male')
print(s1.__dict__)
s1.study()
s1.do_work()
s1.speak('hello')

# ~~ 类的 __mro__ 属性，用于记录属性和方法的查找顺序,记录方法的解析顺序，保存的是一个继承链
print(Student.__mro__)'''

# ## 三种权限
'''# !! python 通过下划线的方式定义三种属性
class Person:
    def __init__(self,name,age,gender):
        self.name = name        # 公有属性：当前类，子类，类外部都可以访问
        self._age = age         # 受保护的属性：当前类和子类中访问
        self.__gender = gender  # 私有属性：只能在当前类中访问
    def speak(self,msg):
        print(f'my name is {self.name},{msg}')
p1 = Person('zhangsan',18,'male')
print(p1.name)
print(p1._age)
print(p1._Person__gender)'''

# ## getter 和 setter
'''class Person:
    def __init__(self,name,age):
        self.__name = name
        self.__age = age
    @property
    def age(self):
        return self.__age
    @age.setter
    def age(self,value):
        if value <= 80:
            self.__age = value
        else:
            print("年龄非法，禁止修改")
    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self,value):
        if len(value) <= 4:
            self.__name = value
        else:
            print("中国人没有四个字以上的名字，外国人滚")
p1 = Person('张三',18)
p2 = Person("李四",79)
print(p1.name)
print(p2.name)
print(p1.age)
print(p2.age)'''


# ## 魔法方法
# !! 以 __xx__ 形式命名的方法被称为魔法方法 类似数据容器的常用方法 如replace split等
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def __str__(self):
        return f'"name":"{self.name}","age":"{self.age}","gender","{self.gender}"'
    def __lt__(self,other):
        return self.age < other.age
    def __gt__(self,other):
        return self.age < other.age
p1 = Person('zhangsan',18,'male')
p2 = Person('lisi',19,'famale')
print(p1 < p2)
print(p1)

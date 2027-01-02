'''

'''
from datetime import datetime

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
'''# !! 以 __xx__ 形式命名的方法被称为魔法方法 类似数据容器的常用方法 如replace split等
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
'''

# ## object类
'''class Person:
    def __init__(self,name):
        self.name = name

p1 = Person('zhangsan')
# !! 使用dir方法可以查看实例身上所有可以访问到的东西
print(dir(p1))
'''

# ## 多态
# $$ 标准多态
'''class Animal:
    def speak(self):
        print('动物正在发出叫声！！')

class Dog(Animal):
    def speak(self):
        print("汪汪汪")
class Cat(Animal):
    def speak(self):
        print("喵喵喵")
class Pig:
    def speak(self):
        print("哼哼哼")
# !! 以下函数中的参数部分是类型注解
def make_sound(animal:Animal):
    animal.speak()
a1 = Animal()
d1 = Dog()
c1 = Cat()
p1 = Pig()
make_sound(a1)
make_sound(d1)
make_sound(c1)
make_sound(p1) # 因为python不会进行类型检查，所以这里不会报错 但是其他语言的这里会报错
'''
# $$ 鸭子多态
'''# 一个东西走路像鸭子，叫起来也像鸭子，那他就是鸭子
class Dog:
    def speak(self):
        print("汪汪汪")
class Cat:
    def speak(self):
        print("喵喵喵")
class Pig:
    def speak(self):
        print("哼哼哼")
class Computer:
    def speak(self):
        print("滋滋滋")
def make_sound(animal):
    animal.speak()
d1 = Dog()
c1 = Cat()
p1 = Pig()
computer1 = Computer()
make_sound(d1)
make_sound(c1)
make_sound(p1)
make_sound(computer1)'''

# ## 抽象类
'''# !! 一个类继承了abc之后他就是抽象类，作为子类的规范使用，并实现其中定义的抽象方法
from abc import ABC,abstractmethod
class MustRun(ABC):
    @abstractmethod
    def run(self):
        pass
    def speak(self):
        print(f'hello my name is {self.name}')
class Person(MustRun):
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender
    def run(self):
        print(f'my name is {self.name},i am running')
p1 = Person('zhangsan',19,'male')
p1.run()
p1.speak()'''

# 小练习
# $$ 自己写的
"""class Person:
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender
class Student(Person):
    grade = None
    def __init__(self,name,age,gender,sid):
        super().__init__(name,age,gender)
        self.sid = sid
class Manager:
    students = []
    def __init__(self):
        pass
    def create_id(self):
        the_first_half = str(datetime.now().year)
        if len(self.students) + 1 > 9:
            the_latter_half = '0' + str(len(self.students) + 1)
        else:
            the_latter_half = '00' + str(len(self.students) + 1)
        return str(the_first_half + the_latter_half)
    def create_student(self):
        begin_len = len(self.students)
        new_id = self.create_id()
        for s in self.students:
            if new_id == s.sid:
                new_id = self.create_id()
                continue
        sname = input('请输入学生的姓名：')
        sage = input('请输入学生的年龄：')
        sgender = input('请输入学生的性别：')
        s = Student(sname,sage,sgender,new_id)
        self.students.append(s)
        end_len = len(self.students)
        if end_len - begin_len == 1:
            print('添加成功！')
    def del_student(self,id):
        for index,s in enumerate(self.students):
            if id == s.sid:
                self.students.pop(index)
                print(f'{id}已被删除')
                break
    def show_students(self):
        print(f"学号\t\t姓名\t年龄\t性别\t成绩列表")
        for s in self.students:
            print(f'{s.sid}\t{s.name}\t{s.age}\t{s.gender}\t{s.grade}')
    def handle_grade_str(self,grade):
        grade_in_each_subject = grade.split(',')
        temporary_list = []
        for i in grade_in_each_subject:
            # 科目
            subject = i.split('-')[0]
            # 分数
            grade = i.split('-')[1]
            temporary_list.append({subject: grade})
        return temporary_list
    def grade_entry(self,id,grade):
        '''
        :descript: 成绩录入
        :param id: 学生学号
        :param grade: 语文-90,数学-80 以此为例
        '''
        for s in self.students:
            if id == s.sid:
                # 各科成绩列表 ['语文-90','数学-80']
                s.grade = self.handle_grade_str(grade)

# 主菜单
flag = True
manager = Manager()
while flag:
    print("************学生管理************")
    print("***********1. 添加学生*************")
    print("***********2. 删除学生*************")
    print("***********3. 查看所有学生************")
    print("***********4. 录入成绩************")
    print("***********5. 退出************")
    chose = input('请输入您的选择：')
    if chose == '1':
        manager.create_student()
    elif chose == '2':
        did = input('请输入要删除的学生id：')
        manager.del_student(did)
    elif chose == '3':
        manager.show_students()
    elif chose == '4':
        sid = input('请输入要录入成绩的学生id：')
        print('请以以下格式添加学生成绩：')
        print('语文-100,数学-80,英语-60')
        grade = input('请输入成绩：')
        manager.grade_entry(sid,grade)
    elif chose == '5':
        confirm = input('确定要退出吗？yes/no：')
        if confirm == 'yes':
            flag = False
        else:
            continue"""
# $$ AI写的
'''from datetime import datetime
from typing import Optional


# ==================== 数据层 ====================

class Person:
    """人员基类：只放所有人员共有的实例属性。"""

    def __init__(self, name: str, age: int, gender: str) -> None:
        self.name = name
        self.age = age
        self.gender = gender


class Student(Person):
    """学生类。

    - count 是类属性：统计历史累计人数，只增不减，用于生成学号。
    - 姓名/年龄/性别/学号/成绩都是实例属性：每个学生各自一份。
    """

    count: int = 0                       # 类属性：共享计数器

    def __init__(self, name: str, age: int, gender: str) -> None:
        super().__init__(name, age, gender)          # 复用父类初始化

        Student.count += 1                            # 用类名改类属性
        self.sid: str = f"{datetime.now().year}{Student.count:03d}"
        self.scores: dict[str, float] = {}            # 实例属性，映射用 dict

    def add_score(self, subject: str, score: float) -> None:
        self.scores[subject] = score

    def cal_avg(self) -> float:
        if not self.scores:
            return 0.0
        return sum(self.scores.values()) / len(self.scores)

    def __str__(self) -> str:                         # 对象自己负责展示
        return (
            f"{self.sid}\t{self.name}\t{self.age}\t{self.gender}\t"
            f"{self.scores}\t平均分:{self.cal_avg():.2f}"
        )


# ==================== 业务层 ====================

class Manager:
    """管理类：数据放实例属性，业务方法围绕 self.students 操作。"""

    def __init__(self) -> None:
        self.students: list[Student] = []             # 实例属性，不用类属性！

    # ---------- 工具 ----------
    @staticmethod
    def parse_scores(text: str) -> dict[str, float]:
        """把 '语文-90,数学-80' 解析成 {'语文': 90.0, '数学': 80.0}。

        独立于实例，用 staticmethod；处理中文逗号、空白、格式错误。
        """
        result: dict[str, float] = {}
        normalized = text.replace("，", ",")          # 兼容中文逗号
        for item in normalized.split(","):
            item = item.strip()
            if not item:
                continue
            if "-" not in item:
                print(f"格式错误，已跳过：{item}")
                continue
            subject, score_str = item.split("-", 1)
            try:
                result[subject.strip()] = float(score_str)
            except ValueError:
                print(f"分数不是数字，已跳过：{item}")
        return result

    def _find(self, sid: str) -> Optional[Student]:
        """按学号查找，找不到返回 None。避免到处写 for + 静默返回。"""
        for stu in self.students:
            if stu.sid == sid:
                return stu
        return None

    # ---------- 业务 ----------
    def add_student(self) -> None:
        name = input("请输入学生姓名：").strip()
        try:
            age = int(input("请输入学生年龄："))
        except ValueError:
            print("年龄必须是整数，添加失败！")
            return
        gender = input("请输入学生性别：").strip()

        stu = Student(name, age, gender)
        self.students.append(stu)
        print(f"添加成功！学号是：{stu.sid}")

    def del_student(self) -> None:
        sid = input("请输入要删除的学生学号：").strip()
        stu = self._find(sid)
        if stu is None:
            print(f"学号 {sid} 不存在，删除失败！")
            return
        self.students.remove(stu)
        print(f"已删除学号 {sid} 的学生。")

    def show_students(self) -> None:
        if not self.students:
            print("暂无学生信息。")
            return
        print("学号\t\t姓名\t年龄\t性别\t成绩\t平均分")
        for stu in self.students:
            print(stu)                                # 用 __str__

    def grade_entry(self) -> None:
        sid = input("请输入要录入成绩的学生学号：").strip()
        stu = self._find(sid)
        if stu is None:
            print(f"学号 {sid} 不存在，录入失败！")
            return
        print("格式示例：语文-100,数学-80,英语-60")
        text = input("请输入成绩：")
        parsed = Manager.parse_scores(text)
        if not parsed:
            print("没有解析到有效成绩。")
            return
        for subject, score in parsed.items():
            stu.add_score(subject, score)
        print("成绩录入成功！")

    # ---------- 主循环 ----------
    def run(self) -> None:
        menu = {
            "1": ("添加学生", self.add_student),
            "2": ("删除学生", self.del_student),
            "3": ("查看所有学生", self.show_students),
            "4": ("录入成绩", self.grade_entry),
        }
        while True:
            print("\n************学生管理************")
            for key, (label, _) in menu.items():
                print(f"{key}. {label}")
            print("5. 退出")

            choice = input("请输入操作编号：").strip()
            if choice == "5":
                if input("确定退出吗？yes/no：").strip().lower() == "yes":
                    print("系统退出。。。")
                    break
                continue
            action = menu.get(choice)
            if action is None:
                print("输入有误！")
            else:
                action[1]()


if __name__ == "__main__":
    Manager().run()'''
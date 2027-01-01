# 列表 list
# 定义列表
'''list1 = [1, 2, 3, 4, 5, 5]
# 定义空列表
list2 = []
list3 = list()
'''

# 列表的增删改查
# 新增
'''list1 = [1,2,3]
list1.append(4)
print(list1)
list1.insert(0,0)
print(list1)
list2 = [-2,-1]
list2.extend(list1)
print(list2)'''
# 删除
'''list1 = [1,2,3,4,5]
print(list1.pop(1))     # 删除指定位置的元素，并将删除的元素返回
list1.remove(1)         # 删除列表中第一次出现的指定值
print(list1)
list1.clear()           # 删除列表中的所有元素
print(list1)
list1.append(1)
print(list1)
del list1[0]
print(list1)'''

# 列表的常用方法
'''fruits = ['香蕉','苹果','橘子','葡萄']
print(fruits.index('香蕉'))   # 返回指定元素在列表中第一次出现的下标
print(fruits.count('苹果'))   # 返回某个元素在列表中出现的次数
fruits.reverse()             # 反转列表
print(fruits)
nums = [5,6,7,1,3,4,9,8,2]
nums.sort()                  # 对列表进行排序
print(nums)
'''

# 适用于所有数据容器的内置函数
'''list1 = [5,8,9,7,1,2,6,4,3]
result = sorted(list1,reverse=True)  # 对容器内容进行排序
print(result)
print(len(list1))               # 返回容器的长度
print(max(list1))               # 返回容器中的最大值
print(min(list1))               # 返回容器中的最小值
print(sum(list1))               # 对容器中的内容进行求和'''

# 列表的循环遍历
# while版
'''list1 = [1,2,3,4,5,6,7,8,9]
index = 0
while index < len(list1):
    print(list1[index])
    index += 1'''
# for版
'''list1 = [1,2,3,4,5,6,7,8,9]
# 最简单版
for i in list1:
    print(i)
# 第二种
for i in range(len(list1)):
    print(list1[i])
# 第三种
for index,item in enumerate(list1):  # 这种写法可以同时获得索引和元素
    print(index,item)
'''

# 列表小练习
'''# 实现一个成绩统计程序，可以对多名学生的成绩进行统计和分析
student_num = int(input("请输入学生数量："))
# 合格人数
number_of_qualified_persons = 0
# 优秀人数
number_of_excellent_persons = 0
scores = []
for i in range(int(student_num)):
    score = int(input(f"请输入第{i + 1}个学生的成绩："))
    scores.append(score)
    if score > 60:
        number_of_qualified_persons += 1
    if score > 90:
        number_of_excellent_persons += 1


print(f"参与此次考试的总人数为：{student_num}")
print(f"此次考试的最高分为：{max(scores)}")
print(f"此次考试的最低分为：{min(scores)}")
print(f"参与此次考试的总合格人数为：{number_of_qualified_persons}")
print("参与此次考试的合格率为：%4.2f %%" % ((number_of_qualified_persons / student_num) * 100))
print(f"参与此次考试的总优秀人数为：{number_of_excellent_persons}")
print("参与此次考试的优秀率为：%4.2f %%" % ((number_of_excellent_persons / student_num) * 100))
print("此次考试的平均分为：%.2f" % (sum(scores) / student_num))

'''

# 列表总结
'''
1. 可以存放不同类型的元素
2. 元素是有序存储的
3. 列表中的元素允许重复
4. 元素是允许修改的
5. 长度不固定，可以随着操作自动调整大小
'''

# 元组
# 元组中的元素不可以修改 但如果元素是可变内容 则可变内容中的是可以修改的
# 定义元组
'''tuple1 = (1,2,3,4,5)
print(tuple1)
# 定义空元组
tuple2 = ()
tuple3 = tuple()
# 定义只有一个元素的元组 必须有一个逗号
tuple4 = (1,)'''

# 元组的常用方法
'''tuple1 = (1,2,3,4)
print(tuple1.index(1)) # 获取元素在元组中第一次出现的下标
print(tuple1.count(2)) # 获取元素在元组中出现的次数
'''
# 元组的常用内置函数
'''t1 = (1,23,3,4)
print(max(t1))          # 返回元组中的最大值
print(min(t1))          # 返回元组中的最小值
print(len(t1))          # 返回元组的长度
print(sorted(t1))       # 返回一个新元组，内容是排序后的旧元组内容
print(sum(t1))          # 返回元组中所有元素的和
'''

# 元组的循环遍历
'''t1 = (1,2,3,4,5,6)
index = 0
while index < len(t1):
    print(t1[index])
    index += 1

for i in t1:
    print(i)

for i in range(len(t1)):
    print(t1[i])

for index,item in enumerate(t1):
    print(index,item)'''

# 函数解包列表及元组传参
# 函数调用时正常传递列表或元组
'''def test(data):
    print(f'我是test函数，我收到的参数是：{data}')
    
t1 = (1,2,3,4,5,6)
l1 = [11,22,33,44,55,66]
test(t1)
test(l1)'''

# 函数调用时，使用*对元素或列表进行解包后再传递
'''def test(*args):
    print(f'我是test函数，我收到的参数是：{args}')

t1 = (1, 2, 3, 4, 5, 6)
l1 = [11, 22, 33, 44, 55, 66]
test(*t1)
test(*l1)

'''

# 字符串
# 字符串的常用方法
'''str1 = '1234561'
print(str1.index('2'))  # 获取指定字符串第一次出现的下标
list1 = str1.split('-') # 按照指定字符进行分割并返回一个列表
print(list1)
str1.replace('123','456') # 将某个子串替换为另一个
print(str1)
print(str1.count('1')) # 统计指定字符在字符串中出现的次数
str2 = str1.strip('1') # 删除字符串两边所有的指定字符
print(str2)
str3 = '666asd666asd66'
print(str3.strip('6'))
'''

# 字符串的常用内置函数
'''str1 = '123123'
print(len(str1))'''

# 字符串的循环遍历
'''index = 0
str2 = '123456789'
while index < len(str2):
    print(str2[index])
    index += 1

for i in str2:
    print(i)

for index,item in enumerate(str2):
    print(index,item)'''

# 序列的切片操作 [起始位置:结束位置:步进]
# 省略 start 就从开头开始，省略 stop 就到结尾结束，省略 step 就默认步长为 1；全部省略 seq[::] 就是复制整个序列。
'''list1 = [1,2,3,4,5,6,7,8,9]
print(list1[0:5:1])
print(list1[0:9:2])
print(list1[::])'''

# 序列的其他操作
'''# 序列相乘
list1 = [1,2,3]
print(list1 * 3)'''

# 集合
# 定义有内容的可变集合
'''s1 = {1,2,3,4,5,6,7}'''
# 定义有内容的不可变集合
'''s2 = frozenset({11,22,33,44,55,66,77})
print(s1,s2)
print(type(s2))'''
# 定义空可变集合
# 不能直接写{}来定义空集合 这样定义出来的是空字典
'''s1 = set()'''
# 定义空不可变集合
'''s2 = frozenset()'''
# 集合中不能嵌套可变集合，但是可以嵌套不可变集合，只有不可变的东西才能安全的放在集合中
'''s1 = frozenset({1,2,3})
s2 = {11,22,33,s1}
print(s2)
'''

# 集合的增删改查 CRUD
# add 向集合中添加元素
'''s1 = {1,2,3,4}
s1.add(5)
print(s1)'''
# update 向集合中添加元素(必须是可迭代对象)
'''s1 = {1,2,3}
s1.update([4,5,6])
print(s1)'''
# remove 从集合中移除指定元素，不存在则报错
'''s1 = {1,2,3}
s1.remove(1)
print(s1)'''
# discard 从集合中移除元素，不存在不报错
'''s1 = {1,2,3}
s1.discard(34)
print(s1)
'''
# pop 从集合中移除任意一个元素，返回被移除的元素
'''s1 = {1,2,3}
print(s1.pop())
'''
# clear 清空集合
'''s1 = {1,2,3}
s1.clear()
print(s1)
'''
# add + remove 实现修改的效果
'''s1 = {1,2,3}
s1.add(4)
s1.remove(1)
print(s1)
'''

# 集合的常用方法
# 集合A.difference(集合B) 返回集合A中不同于集合B的元素
'''s1 = {1,2,3}
s2 = {3,4,5}
print(s1.difference(s2))
'''
# 集合A.difference_update(集合B) 从A中删除B中存在的元素 直接修改A
'''s1 = {1,2,3,4}
s2 = {3,4,5,6}
s1.difference_update(s2) 
print(s1)
'''
# 集合A.union(集合B) 返回并集
'''s1 = {1,2,3}
s2 = {3,4,5}
print(s1.union(s2))
'''
# 集合A.issubset(集合B) 判断A是否为B的子集
'''s1 = {1,2,3}
s2 = {1,2,3,4,5}
print(s1.issubset(s2))'''
# 集合A.issuperset(集合B) 判断集合A是否为集合B的超集
'''s1 = {1,2,3,4,5,6}
s2 = {1,2,3}
print(s1.issuperset(s2))
'''
# 集合A.isdisjoint(集合B) 判断是否不存在交集，不存在返回True
'''s1 = {1,2,3}
s2 = {4,5,6}
print(s1.isdisjoint(s2))
'''

# 集合的数学运算
'''s1 = {1,2,3}
s2 = {3,4,5}
# 并集
print(s1 | s2)
# 交集
print(s1 & s2)
# 差集
print(s1 - s2)
# 对称差集 不同是属于两个集合的元素组成的集合
print(s1 ^ s2)'''

# 集合的循环便利
'''s1 = {1, 2, 3}
for i in s1:
    print(i)'''

# 字典
# 定义有内容的字典
'''d1 = {'name':'zhangsan','age':18,'gender':'male'}
'''
# 定义空字典
'''d2 = {}
d3 = dict()
'''
# 字典中的key必须是不可变类型，但是value可以是任意类型，只有不可变的东西才能作为key
# 字典可以进行嵌套
'''students = {
    1713010247:{
        'name':'zhangsan',
        'age':18,
        'gender':'male'
    },
    1713010248:{
        'name':'lisi',
        'age':18,
        'gender':'famale'
    }
}
print(students)'''

# 字典的增删改查
'''d1 = {'name':'zhangsan','age':13,'gender':'male'}
# 第一种查询方式 如果查询的key不存在则会报错
print(d1['name'])
# 第二种查询方式，如果查询的key不存在则提示自定义内容
print(d1.get('hobby','您查询的key不存在'))
# 新增
d1['hobby'] = ['抽烟','喝酒','烫头']
print(d1)
# 修改 与新增写法一致，如果字典中没有对应的key就是新增，如果有就是修改
d1['name'] = 'lisi'
print(d1)
# 批量修改
d1.update({'name':'wangwu','age':18})
print(d1)
# 删除
del d1['name'] # 删除指定key所对应的键值对
print(d1)
print(d1.pop('age')) # 删除指定key所对应的键值对并返回值
print(d1.pop('class', '删除失败，您想删除的key不存在'))
d1.clear() # 清空字典
print(d1)'''

# 字典的常用方法
'''d1 = {'name':'zhangsan','age':13,'gender':'male'}
# 字典.keys() 返回一个由key组成的dict_keys
# dict_keys 可以被遍历，但是不能通过下标访问元素
print(d1.keys())
# 可以通过python内置的list函数将dict_keys转换成list
list1 = list(d1.keys())
print(list1)
# 字典.values() 返回一个由value组成的dict_values
print(d1.values())
# 字典.items() 返回字典中的所有键值对，每个键值对以元组的形式呈现,并且数据类型和以上相同 也是dict_items
print(d1.items())'''

# 字典的循环遍历
'''d1 = {'name':'zhangsan','age':13,'gender':'male'}
for key in d1:
    print(f'{key}的值是：{d1[key]}')'''

# 通用操作
'''
list() 
tuple()
set()
dict()
str()
以上五个方法都可以即定义空数据容器，也可以将其他类型的数据容器转为本方法对应的数据容器

成员运算符 in / not in 用来判断某个元素是否存在于容器内
d1 = {'name':'zhangsan','age':19}
print('age' in d1)'''

# 数据容器
# 练习1
'''fruits = {
    '苹果': 4.5,
    '香蕉': 3.2,
    '橙子': 5.8,
    '草莓': 12.0,
    '哈密瓜': 8.8
}
# 输出所有的水果
for key in fruits:
    print(key)
# 找到最贵的水果
expensive = 0
for key in fruits:
    if fruits[key] > expensive:
        expensive = fruits[key]
for key in fruits:
    if fruits[key] == expensive:
        print(f"最贵的水果是：{key}")
key = max(fruits,key=fruits.get)
print(key)'''

# 练习2：学生成绩表
'''students = [
    {
        'name': '张三',
        'scores': {'语文': 88, '数学': 92, '英语': 95}
    },
    {
        'name': '李四',
        'scores': {'语文': 75, '数学': 83, '英语': 80}
    },
    {
        'name': '王五',
        'scores': {'语文': 92, '数学': 95, '英语': 88}
    }
]'''
# 计算每个学生的平均分
'''for stu in students:
    scores = stu['scores'].values()
    avg = sum(scores) / len(scores)
    print(f'{stu['name']}的平均分是：{avg:.2f}')'''
# 找到总分最高的学生
'''best_score = 0
best_name = ''
for stu in students:
    sum_score = sum(stu['scores'].values())
    if sum_score > best_score:
        best_score = sum_score
        best_name = stu['name']
print(f'总分最高的学生是：{best_name},分数是：{best_score}')
'''

# 练习3
'''comment = '这家奶茶真好喝，环境也不错，就是价格有点贵，好喝好喝好喝！强烈推荐！'
# 统计好喝出现的次数
print(comment.count('好喝'))
# 将字符串中的贵替换为略高
print(comment.replace('贵','略高'))
# 判断是否包含推荐二字
print('推荐' in comment)
'''

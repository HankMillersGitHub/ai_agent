# 列表 list
# 定义列表
'''list1 = [1, 2, 3, 4, 5, 5]
# 定义空列表
list2 = []
list3 = list()
'''
from ast import literal_eval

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
fruits = ['香蕉','苹果','橘子','葡萄']
print(fruits.index('香蕉'))   # 返回指定元素在列表中第一次出现的下标
print(fruits.count('苹果'))   # 返回某个元素在列表中出现的次数
fruits.reverse()             # 反转列表
print(fruits)
nums = [5,6,7,1,3,4,9,8,2]
nums.sort()                  # 对列表进行排序
print(nums)
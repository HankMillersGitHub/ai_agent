'''
手搓单项链表
每个最小单元由两部分构成 分别是数据域和指针域 指针域存放下一个节点的数据域的地址
'''
class DataArea:
    def __init__(self,data):
        self.data = data

class Pointer:
    def __init__(self,direction):
        self.direction = direction
class SinglyLinkedList(DataArea,Pointer):
    def __init__(self,data,direction):
        DataArea.__init__(data)
        Pointer.__init__(direction)

class MyCircularDeque:

    def __init__(self, k: int):
        self.q=[0]*k
        self.c=k
        self.s=0
        self.r,self.f=0,0
    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False
        self.f=(self.f-1)%self.c
        self.q[self.f]=value
        self.s+=1
        return True
    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False
        self.q[self.r]=value
        self.r=(self.r+1)%self.c
        self.s+=1
        return True
    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False
        self.f=(self.f+1)%self.c
        self.s-=1
        return True
    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False
        self.r=(self.r-1)%self.c
        self.s-=1
        return True
    def getFront(self) -> int:
        if self.isEmpty():
            return -1
        return self.q[self.f]
    def getRear(self) -> int:
        if self.isEmpty():
            return -1
        return self.q[self.r-1]
    def isEmpty(self) -> bool:
        return self.s==0
    def isFull(self) -> bool:
        return self.c==self.s


# Your MyCircularDeque object will be instantiated and called as such:
# obj = MyCircularDeque(k)
# param_1 = obj.insertFront(value)
# param_2 = obj.insertLast(value)
# param_3 = obj.deleteFront()
# param_4 = obj.deleteLast()
# param_5 = obj.getFront()
# param_6 = obj.getRear()
# param_7 = obj.isEmpty()
# param_8 = obj.isFull()
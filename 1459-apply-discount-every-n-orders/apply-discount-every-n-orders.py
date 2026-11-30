class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.d=discount
        self.p=products
        self.pri=prices
        self.c=0
    def getBill(self, product: list[int], amount: list[int]) -> float:
        total,t=0,0
        self.c+=1
        for i in range(len(product)):
            ind=self.p.index(product[i])
            t+=amount[i]*self.pri[ind]
        if self.c==(self.n):
            total=t*(100-self.d)/100
            self.c=0
        else:
            total=t
        return total


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
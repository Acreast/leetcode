# Last updated: 12/1/2026, 12:51:45 AM
1class Cashier:
2
3    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
4        self.discount = discount
5        self.prod_price_dict = dict(zip(products,prices))
6        self.n = n
7        self.counter = 0
8
9    def getBill(self, product: list[int], amount: list[int]) -> float:
10        self.counter += 1
11        bill = 0
12        for i in range(len(product)):
13            bill += self.prod_price_dict.get(product[i]) * amount[i]
14         
15        if self.counter % self.n == 0:
16            bill = bill * ((100 - self.discount) / 100)
17        
18        return bill
19
20
21# Your Cashier object will be instantiated and called as such:
22# obj = Cashier(n, discount, products, prices)
23# param_1 = obj.getBill(product,amount)
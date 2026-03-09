from collections import deque

class FlashSaleInventory:

    def __init__(self):
        self.stock = {}
        self.waiting = {}

    def addProduct(self, productId, quantity):
        self.stock[productId] = quantity
        self.waiting[productId] = deque()

    def checkStock(self, productId):
        return self.stock.get(productId,0)

    def purchaseItem(self, productId, userId):

        if self.stock.get(productId,0) > 0:
            self.stock[productId] -= 1
            return f"Success. Remaining stock: {self.stock[productId]}"
        else:
            self.waiting[productId].append(userId)
            return f"Added to waiting list position {len(self.waiting[productId])}"


inventory = FlashSaleInventory()

inventory.addProduct("IPHONE15_256GB",100)

print(inventory.checkStock("IPHONE15_256GB"))
print(inventory.purchaseItem("IPHONE15_256GB",12345))
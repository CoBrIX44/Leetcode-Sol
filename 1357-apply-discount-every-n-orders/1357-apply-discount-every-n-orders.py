class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.multiplier = (100 - discount) / 100.0
        self.count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        subtotal = sum(self.price_map[p] * qty for p, qty in zip(product, amount))
        
        if self.count % self.n == 0:
            return subtotal * self.multiplier
        return float(subtotal)

class ShoppingCart:
    def calculate_total(self, *args):
        total = 0
        for arg in args:
            total += arg
        return total
shoppingcart = ShoppingCart()
print(shoppingcart.calculate_total(200, 300))
print(shoppingcart.calculate_total(200, 300, 700))
print(shoppingcart.calculate_total(500, 800, 1200))

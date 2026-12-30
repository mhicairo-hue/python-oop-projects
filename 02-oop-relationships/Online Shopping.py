class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self):
        self.products = []

    # Aggregation: ShoppingCart holds existing Product objects
    def add_product(self, product):
        self.products.append(product)


class Customer:
    def __init__(self, name, cart=None):
        self.name = name
        self.cart = cart if cart is not None else ShoppingCart()

    # Association: Customer uses a ShoppingCart to add products
    def add_to_cart(self, product, cart=None):
        target_cart = cart if cart is not None else self.cart
        target_cart.add_product(product)


class OrderItem:
    def __init__(self, product, quantity=1):
        self.product = product
        self.quantity = quantity

    def subtotal(self):
        return self.product.price * self.quantity


class Order:
    def __init__(self, cart):
        # Composition: Order creates and owns OrderItem objects
        self.items = [OrderItem(product) for product in cart.products]

    def total_price(self):
        return sum(item.subtotal() for item in self.items)


cart = ShoppingCart()
customer = Customer("Ahmed", cart)

customer.add_to_cart(Product("Laptop", 20000))
customer.add_to_cart(Product("Mouse", 500))
customer.add_to_cart(Product("Keyboard", 1000))

order = Order(customer.cart)

print("Total Order Price:", order.total_price())
class Cart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        self.products.remove(product)

    def total_price(self):
        total = 0
        for p in self.products:
            total += p.price
        return total

    def get_products_by_category(self, category_name):
        filtered_list = []
        for product in self.products:
            if product.category == category_name:
                filtered_list.append(product)
        return filtered_list

    def __len__(self):
        return len(self.products)
    
    def __contains__(self, product):
        return product in self.products

    def __str__(self):
        output = "Zawartość koszyka:\n"
        for product in self.products:
            output += f"{product}\n"
        output += f"Łączna cena: {self.total_price()}"
        return output
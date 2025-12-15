class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def __str__(self):
        return f"Produkt: {self.name}, cena: {self.price}, kategoria: {self.category}"
    
    def __repr__(self):
        return f"Product('{self.name}', {self.price}, {self.category})"
    
    def __eq__(self, other):
        if (self.category == other.category and self.name == other.name):
            return True
        else:
            return False
        
    def __lt__(self, other):
        if (self.price < other.price):
            return True
        else:
            return False
    
    def __len__(self):
        return len(self.name)
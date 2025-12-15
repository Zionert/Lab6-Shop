from models.product import Product
from logic.cart import Cart
from logic.discounts import apply_discount

def main():
    p1 = Product("Laptop", 3500, "elektronika")
    p2 = Product("Smartfon", 2000, "elektronika")
    p3 = Product("Jabłko", 2.5, "spożywcze")
    
    p1_duplicate = Product("Laptop", 9999, "elektronika") 

    print("--- Tworzenie Produktów ---")
    print(p1)
    print(p3)

    print("\n--- Porównania ---")
    if p1 == p1_duplicate:
        print(f"'{p1.name}' jest równy '{p1_duplicate.name}' (Ta sama nazwa i kategoria)")
    else:
        print("Produkty nie są równe")

    if p3 < p1:
        print(f"'{p3.name}' jest tańszy niż '{p1.name}'")

    print("\n--- Sortowanie po Cenie ---")
    product_list = [p1, p2, p3]
    print("Przed sortowaniem:", [p.name for p in product_list])
    
    product_list.sort() 
    
    print("Po sortowaniu: ", [p.name for p in product_list])

    print("\n--- Koszyk Zakupowy ---")
    cart = Cart()
    
    cart.add_product(p1)
    cart.add_product(p2)
    cart.add_product(p3)
    
    print(f"Liczba produktów w koszyku: {len(cart)}") 
    print(f"Czy Laptop jest w koszyku? {p1 in cart}") 
    
    cart.remove_product(p2)
    print("Usunięto Smartfon.")

    print("\n--- Podsumowanie Koszyka ---")
    print(cart) 

    print("\n--- Filtrowanie: 'elektronika' ---")
    electronics = cart.get_products_by_category("elektronika")
    for item in electronics:
        print(item.name)

    print("\n--- Naliczenie Rabatu ---")
    apply_discount(p1, 10) 
    
    print("\n--- Koszyk po Rabacie ---")
    print(cart) 
    
if __name__ == "__main__":
    main()
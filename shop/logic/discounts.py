def apply_discount(product, percentage):
    if percentage > 0 and percentage <= 100:
        discount_amount = product.price * (percentage / 100)
        product.price -= discount_amount
        print(f"Rabat {percentage}% naliczony dla {product.name}. Nowa cena: {product.price:.2f}")
    else:
        print("Nieprawidłowy procent rabatu.")
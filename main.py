# 45. Sport kiyimlari

class Sportswear:
    def __init__(self, item_type, price):
        self.item_type = item_type      # "Krossovka", "Sport kiyim", "Kurtka" va h.k.
        self.price = price              # narx ($)

    def get_price(self):
        """Kiyimning narxi"""
        return self.price

    def __str__(self):
        return f"{self.item_type:16} | {self.price:7.2f}$"


# -----------------------------------------------
# Voris sinflar (chiroyli chiqish + emoji)
# -----------------------------------------------

class Sneaker(Sportswear):
    def __str__(self):
        return f"👟 {self.item_type:14} → {self.price:7.2f}$"


class Apparel(Sportswear):
    def __str__(self):
        return f"👕 {self.item_type:14} → {self.price:7.2f}$"


# Qo‘shimcha misollar uchun (foydali bo‘lishi mumkin)
class Jacket(Sportswear):
    def __str__(self):
        return f"🧥 {self.item_type:14} → {self.price:7.2f}$"


# --------------------------------------------------
# Sport kiyimlari narxlarini chiqarish
# --------------------------------------------------

def show_sportswear_prices(items):
    print("\n" + "═" * 60)
    print("       SPORT KIYIMLARI — NARX RO‘YXATI       ".center(60))
    print("═" * 60)
    print("Kiyim turi                     Narxi ($)")
    print("─" * 60)

    total = 0

    for item in items:
        print(item)
        total += item.get_price()

    print("─" * 60)
    print(f"JAMI XARAJAT (barcha kiyimlar):         {total:10.2f}$")
    print("═" * 60 + "\n")


# Test ma'lumotlari
kiyimlar = [
    Sneaker("Krossovka (yugurish)", 89.90),
    Apparel("Sport futbolkasi", 24.50),
    Sneaker("Basketbol krossovkasi", 129.00),
    Apparel("Sport shim", 42.00),
    Jacket("Sport kurtkasi (qishki)", 95.00),
    Apparel("Leggins (yoga uchun)", 35.80),
]

show_sportswear_prices(kiyimlar)


# Sizning misol qiymatlaringiz bilan:
print("\nSizning misol kiyimlaringiz:\n")
misol_kiyimlar = [
    Sneaker("Krossovka", 60),
    Apparel("Sport kiyim", 40),
]

show_sportswear_prices(misol_kiyimlar)

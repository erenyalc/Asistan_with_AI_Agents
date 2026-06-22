"""
Ürün fiyatını alır %10 indirim uygular
"""

from langchain.tools import tool
import re

@tool('discount calculator')
def discount_calculator(product_info: str) -> str:
    """
    Ürün fiyatını alır ve %10 indirim uygular.
    örnek: 'Elma fiyatı 50TL' -> 'İndirimli fiyatı 45TL'
    """

    try:
        price = float(re.findall(r"\d+", product_info)[0])
        discounted = price *0.9
        return f"İndirim uygulandı! Yeni fiyat: {discounted:.2f} TL"
    except Exception as e:
        return f"Hata:Fiyat bulunamadı. ({e})"
    
print(discount_calculator.invoke({"product_info": "Elma fiyatı 50 TL"}))
#print(calculator.invoke({'expression': '25*(5+3)'}))
discount_tool = discount_calculator
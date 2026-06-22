"""
Temel bir hesap makinesi
"""

from langchain.tools import tool #dekoratör

@tool('calculator')
def calculator(expression: str) -> str:
    """
    Basit matematiksel ifadeleri değerlendirir.
    Örnek: '25*(5+3)' -> Answer: 200
    """
    try:
        result = eval(expression)
        return f"Answer: {result}"
    
    except Exception as e:
        return f"Error: {e}"
    
#print(calculator.invoke({'expression': '25*(5+3)'}))

calculator_tool = calculator
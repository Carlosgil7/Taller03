import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from funciones.Factorial import factorial

def test_factorial():
    assert factorial(5) == 120
    assert factorial(0) == 1

test_factorial()
print("Test de factorial correcto")
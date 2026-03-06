import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))  # agrega la carpeta raíz al path

from funciones.Espar import es_par

def test_par():
    assert es_par(2) == True
    assert es_par(3) == False

test_par()
print("Test de número par correcto")
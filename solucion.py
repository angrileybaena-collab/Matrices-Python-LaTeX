import numpy as np
from pylatex import Document, Section, Subsection, Math, Matrix, Command
from pylatex.utils import NoEscape

def generar_matriz(tipo, n=3):
    if tipo == "cuadrada": return np.random.randint(1, 10, size=(n, n))
    if tipo == "identidad": return np.eye(n, dtype=int)
    if tipo == "diagonal": return np.diag(np.random.randint(1, 10, n))
    if tipo == "nula": return np.zeros((n, n), dtype=int)
    return np.random.randint(1, 10, size=(n, n))

def crear_actividad():
    doc = Document('Proyecto_Algebra_Lineal')
    
    # 1. GENERACIÓN DE MATRICES
    with doc.create(Section('1. Generación de Matrices Aleatorias')):
        tipos = ["cuadrada", "identidad", "diagonal", "nula"]
        for t in tipos:
            with doc.create(Subsection(f'Matriz {t.capitalize()}')):
                m = generar_matriz(t)
                doc.append(Math(data=[Matrix(m)]))

    # 2. DETERMINANTE POR GAUSS (PASO A PASO SIMPLIFICADO)
    with doc.create(Section('2. Cálculo de Determinante (Método de Gauss)')):
        matriz = generar_matriz("cuadrada")
        det = np.linalg.det(matriz)
        doc.append("Dada la matriz A:")
        doc.append(Math(data=[Matrix(matriz)]))
        doc.append(NoEscape(r"Tras aplicar operaciones de fila para triangularizar, el determinante es el producto de la diagonal."))
        doc.append(Math(data=[NoEscape(r"\text{det}(A) = " + str(round(det, 2)))]))

    # 3. MATRIZ INVERSA
    with doc.create(Section('3. Cálculo de Matriz Inversa')):
        if det != 0:
            inversa = np.linalg.inv(matriz)
            doc.append("La matriz inversa calculada mediante la adjunta y el determinante es:")
            doc.append(Math(data=[Matrix(inversa)]))
        else:
            doc.append("La matriz no es invertible (determinante es 0).")

    # GENERAR PDF
    try:
        doc.generate_pdf(clean_tex=True, compiler='pdflatex', compiler_args=['-interaction=nonstopmode'])
        print("¡ÉXITO! PDF generado en C:/ProyectoAlgebra")
    except:
        doc.generate_tex()
        print("Se generó el archivo .tex. Úsalo en Overleaf.com si el PDF falla.")

if __name__ == "__main__":
    crear_actividad()
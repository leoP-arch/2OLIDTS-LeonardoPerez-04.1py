#!/usr/bin/env python3

from typing import List, Tuple
import argparse
import random
import sys


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Captura e impresion de una matriz 2D (interactivo o aleatorio)."
    )
    parser.add_argument("--rows", "-r", type=int, default=3, help="Numero de filas (por defecto: 3).")
    parser.add_argument("--cols", "-c", type=int, default=3, help="Numero de columnas (por defecto: 3).")
    parser.add_argument(
        "--random",
        "-R",
        action="store_true",
        help="Rellenar la matriz con valores enteros aleatorios en lugar de solicitar entrada.",
    )
    parser.add_argument("--min", type=int, default=0, help="Valor minimo para --random (inclusive).")
    parser.add_argument("--max", type=int, default=100, help="Valor maximo para --random (inclusive).")
    return parser.parse_args()


def prompt_int(prompt: str) -> int:
    
    while True:
        try:
            value = input(prompt)
            return int(value)
        except ValueError:
            print("Entrada invalida: por favor introduzca un entero.")
        except (KeyboardInterrupt, EOFError):
            print("\nEntrada interrumpida. Saliendo.")
            sys.exit(1)


def create_matrix(rows: int, cols: int) -> List[List[int]]:
    
    return [[0] * cols for _ in range(rows)]


def fill_matrix_interactive(matrix: List[List[int]]) -> None:
    
    rows, cols = len(matrix), len(matrix[0]) if matrix else 0
    print("Captura interactiva de valores (introduzca enteros).")
    for r in range(rows):
        for c in range(cols):
            prompt = f"Ingrese el valor para la posicion [{r}][{c}]: "
            matrix[r][c] = prompt_int(prompt)


def fill_matrix_random(matrix: List[List[int]], value_range: Tuple[int, int]) -> None:
    
    mn, mx = value_range
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            matrix[r][c] = random.randint(mn, mx)


def pretty_print_matrix(matrix: List[List[int]]) -> None:
   
    if not matrix:
        print("<matriz vacia>")
        return

  
    max_width = max(len(str(item)) for row in matrix for item in row)
    print("\nLos valores de la matriz son:\n")
    for row in matrix:
        print(" ".join(f"{item:>{max_width}}" for item in row))


def main() -> None:
    args = parse_args()

    if args.rows <= 0 or args.cols <= 0:
        print("Las dimensiones deben ser enteros positivos.")
        sys.exit(1)

    matrix = create_matrix(args.rows, args.cols)

    try:
        if args.random:
            fill_matrix_random(matrix, (args.min, args.max))
        else:
            print("Modo interactivo (pulse Ctrl+C para salir).")
            fill_matrix_interactive(matrix)

        pretty_print_matrix(matrix)
    except KeyboardInterrupt:
        print("\nEjecucion interrumpida por el usuario.")
        sys.exit(1)


if __name__ == "__main__":
    main()
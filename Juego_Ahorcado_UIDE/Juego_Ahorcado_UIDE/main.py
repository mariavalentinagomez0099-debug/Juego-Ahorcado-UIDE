"""Punto de entrada del proyecto. Ejecutar: python main.py"""
import tkinter as tk
from src.interfaz import InterfazAhorcado


def main():
    raiz = tk.Tk()
    InterfazAhorcado(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()

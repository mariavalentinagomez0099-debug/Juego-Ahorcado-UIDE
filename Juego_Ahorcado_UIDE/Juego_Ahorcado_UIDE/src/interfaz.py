"""Capa de presentación: interfaz de escritorio desarrollada con Tkinter."""
from __future__ import annotations
import tkinter as tk
from tkinter import messagebox, ttk

from .juego import PartidaAhorcado, MAX_ERRORES
from .palabras import BancoPalabras

FONDO = "#f5f7fb"
TINTA = "#172840"
AZUL = "#176e9b"
CLARO = "#eaf4fb"
VERDE = "#176f54"
ROJO = "#b84e4e"


class InterfazAhorcado:
    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        self.raiz.title("Juego del Ahorcado | Proyecto UIDE")
        self.raiz.geometry("780x740")
        self.raiz.minsize(650, 690)
        self.raiz.configure(bg=FONDO)
        self.banco = BancoPalabras()
        self.partida: PartidaAhorcado | None = None
        self.marco_actual: tk.Frame | None = None
        self.mensaje_var = tk.StringVar(value="")
        self.palabra_var = tk.StringVar(value="")
        self.restantes_var = tk.StringVar(value="")
        self.utilizadas_var = tk.StringVar(value="")
        self.raiz.bind("<Key>", self.al_pulsar_tecla)
        self.mostrar_menu()

    def limpiar(self):
        if self.marco_actual is not None:
            self.marco_actual.destroy()
        self.marco_actual = tk.Frame(self.raiz, bg=FONDO, padx=28, pady=25)
        self.marco_actual.pack(fill="both", expand=True)

    def titulo(self, texto: str, subtitulo: str):
        tk.Label(self.marco_actual, text=texto, font=("Arial", 28, "bold"),
                 bg=FONDO, fg=TINTA).pack(pady=(0, 4))
        tk.Label(self.marco_actual, text=subtitulo, font=("Arial", 12),
                 bg=FONDO, fg=AZUL).pack(pady=(0, 9))

    def boton(self, padre, texto, funcion, ancho=24):
        return tk.Button(padre, text=texto, command=funcion, bg=AZUL, fg="white",
                         activebackground="#125779", activeforeground="white",
                         font=("Arial", 12, "bold"), relief="flat", padx=15,
                         pady=11, cursor="hand2", width=ancho)

    def mostrar_menu(self):
        self.partida = None
        self.limpiar()
        self.titulo("JUEGO DEL AHORCADO", "Actividad de desarrollo de software • UIDE")
        tk.Label(self.marco_actual, text="Adivina la palabra antes de cometer seis errores.",
                 font=("Arial", 15), bg=FONDO, fg=TINTA).pack(pady=(40, 40))
        self.boton(self.marco_actual, "Iniciar nueva partida", self.mostrar_configuracion).pack(pady=12)
        self.boton(self.marco_actual, "Cómo jugar", self.mostrar_instrucciones).pack(pady=12)
        self.boton(self.marco_actual, "Salir", self.raiz.destroy).pack(pady=12)

    def mostrar_instrucciones(self):
        messagebox.showinfo("Instrucciones", "Selecciona una categoría y dificultad.\n\n"
                            "El programa escoge una palabra al azar.\n"
                            "Escribe letras (o usa los botones).\n"
                            "Los aciertos revelan las posiciones de la letra.\n"
                            "Los errores dibujan al ahorcado: máximo seis.\n"
                            "Las entradas inválidas y repetidas no descuentan intentos.\n\n"
                            "Ganas al descubrir la palabra completa.")

    def mostrar_configuracion(self):
        self.partida = None
        self.limpiar()
        self.titulo("CONFIGURAR PARTIDA", "Selecciona la categoría y el nivel de dificultad")
        panel = tk.Frame(self.marco_actual, bg=CLARO, padx=35, pady=35)
        panel.pack(pady=45)
        tk.Label(panel, text="Categoría", bg=CLARO, fg=TINTA,
                 font=("Arial", 13, "bold")).pack(pady=(0, 7))
        categoria = ttk.Combobox(panel, values=self.banco.categorias(), state="readonly", width=28,
                                 font=("Arial", 12))
        categoria.current(0)
        categoria.pack(pady=(0, 24))
        tk.Label(panel, text="Dificultad", bg=CLARO, fg=TINTA,
                 font=("Arial", 13, "bold")).pack(pady=(0, 7))
        dificultad = ttk.Combobox(panel, values=self.banco.dificultades(), state="readonly", width=28,
                                  font=("Arial", 12))
        dificultad.current(0)
        dificultad.pack(pady=(0, 20))
        self.boton(panel, "Comenzar", lambda: self.iniciar_partida(categoria.get(), dificultad.get())).pack(pady=10)
        self.boton(self.marco_actual, "Volver al menú", self.mostrar_menu).pack(pady=10)

    def iniciar_partida(self, categoria: str, dificultad: str):
        try:
            palabra = self.banco.elegir(categoria, dificultad)
        except ValueError as error:
            messagebox.showerror("Configuración inválida", str(error))
            return
        self.partida = PartidaAhorcado(palabra, categoria, dificultad)
        self.mensaje_var.set("¡Partida iniciada! Elige una letra.")
        self.mostrar_partida()

    def mostrar_partida(self):
        self.limpiar()
        self.titulo("ADIVINA LA PALABRA", f"{self.partida.categoria} • Nivel {self.partida.dificultad}")
        centro = tk.Frame(self.marco_actual, bg=FONDO)
        centro.pack(fill="x", padx=5)
        self.lienzo = tk.Canvas(centro, width=270, height=220, bg="white",
                                highlightthickness=1, highlightbackground="#d9e4ec")
        self.lienzo.pack(pady=(0, 5))
        tk.Label(self.marco_actual, textvariable=self.palabra_var, font=("Courier New", 22, "bold"),
                 fg=TINTA, bg=FONDO).pack(pady=(2, 2))
        tk.Label(self.marco_actual, textvariable=self.restantes_var, font=("Arial", 12, "bold"),
                 fg=AZUL, bg=FONDO).pack()
        tk.Label(self.marco_actual, textvariable=self.utilizadas_var, font=("Arial", 10),
                 fg=TINTA, bg=FONDO).pack(pady=(4, 5))
        self.teclado = tk.Frame(self.marco_actual, bg=FONDO)
        self.teclado.pack(pady=3)
        letras = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
        self.botones_letra = {}
        for posicion, letra in enumerate(letras):
            boton = tk.Button(self.teclado, text=letra, width=3, padx=4, pady=7,
                              font=("Arial", 10, "bold"), fg=TINTA, bg="white",
                              command=lambda l=letra: self.intentar(l))
            boton.grid(row=posicion // 9, column=posicion % 9, padx=3, pady=3)
            self.botones_letra[letra] = boton
        tk.Label(self.marco_actual, textvariable=self.mensaje_var, font=("Arial", 11),
                 bg=FONDO, fg=VERDE, wraplength=600).pack(pady=(10, 5))
        pie = tk.Frame(self.marco_actual, bg=FONDO)
        pie.pack(pady=5)
        self.boton(pie, "Nueva partida", self.mostrar_configuracion, 17).pack(side="left", padx=5)
        self.boton(pie, "Menú principal", self.mostrar_menu, 17).pack(side="left", padx=5)
        self.actualizar_vista()

    def actualizar_vista(self):
        if not self.partida:
            return
        p = self.partida
        self.palabra_var.set(p.palabra_oculta if p.estado != "perdida" else " ".join(p.palabra))
        self.restantes_var.set(f"Errores: {p.errores}/{MAX_ERRORES}     •     Intentos restantes: {p.intentos_restantes}")
        self.utilizadas_var.set("Letras usadas: " + (", ".join(sorted(p.letras_utilizadas)) or "ninguna"))
        for letra, boton in self.botones_letra.items():
            boton.configure(state=("disabled" if p.estado != "jugando" or letra in p.letras_utilizadas
                                     else "normal"))
        self.dibujar_ahorcado(p.errores)

    def dibujar_ahorcado(self, errores: int):
        c = self.lienzo
        c.delete("all")
        gris = "#536577"
        c.create_line(40, 206, 200, 206, width=4, fill=gris)
        c.create_line(85, 206, 85, 16, width=4, fill=gris)
        c.create_line(85, 16, 170, 16, width=4, fill=gris)
        c.create_line(170, 16, 170, 43, width=3, fill=gris)
        pasos = [
            lambda: c.create_oval(147, 43, 193, 83, width=3, outline=ROJO),
            lambda: c.create_line(170, 83, 170, 137, width=3, fill=ROJO),
            lambda: c.create_line(170, 99, 131, 120, width=3, fill=ROJO),
            lambda: c.create_line(170, 99, 209, 120, width=3, fill=ROJO),
            lambda: c.create_line(170, 137, 135, 185, width=3, fill=ROJO),
            lambda: c.create_line(170, 137, 205, 185, width=3, fill=ROJO),
        ]
        for paso in pasos[:errores]:
            paso()

    def intentar(self, letra: str):
        if not self.partida or self.partida.estado != "jugando":
            return
        resultado = self.partida.intentar(letra)
        self.mensaje_var.set(resultado.mensaje)
        self.actualizar_vista()
        if self.partida.estado in ("ganada", "perdida"):
            self.raiz.after(120, lambda: messagebox.showinfo("Resultado", resultado.mensaje +
                         "\n\nPuedes seleccionar 'Nueva partida' para volver a jugar."))

    def al_pulsar_tecla(self, evento):
        if self.partida and self.partida.estado == "jugando" and len(evento.char) == 1:
            self.intentar(evento.char)

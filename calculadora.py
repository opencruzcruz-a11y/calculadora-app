#!/usr/bin/env python3
import tkinter as tk
from tkinter import font

class Calculadora:
    def __init__(self, root):
        self.root = root
        root.title("Calculadora")
        root.configure(bg="#1c1c1e")
        root.geometry("320x460")
        root.resizable(False, False)

        self.expresion = ""
        self.fuente_display = font.Font(family="Helvetica", size=36, weight="normal")
        self.fuente_boton = font.Font(family="Helvetica", size=18)

        self.display = tk.Label(
            root, text="0", anchor="e", bg="#1c1c1e", fg="white",
            font=self.fuente_display, padx=20, pady=20,
        )
        self.display.pack(fill="x")

        botones = [
            ("C", "#a5a5a5", "#000"), ("±", "#a5a5a5", "#000"), ("%", "#a5a5a5", "#000"), ("÷", "#ff9500", "#fff"),
            ("7", "#333", "#fff"),    ("8", "#333", "#fff"),    ("9", "#333", "#fff"),    ("×", "#ff9500", "#fff"),
            ("4", "#333", "#fff"),    ("5", "#333", "#fff"),    ("6", "#333", "#fff"),    ("-", "#ff9500", "#fff"),
            ("1", "#333", "#fff"),    ("2", "#333", "#fff"),    ("3", "#333", "#fff"),    ("+", "#ff9500", "#fff"),
            ("0", "#333", "#fff"),    (".", "#333", "#fff"),    ("⌫", "#333", "#fff"),    ("=", "#ff9500", "#fff"),
        ]

        marco = tk.Frame(root, bg="#1c1c1e")
        marco.pack(expand=True, fill="both", padx=10, pady=10)

        for i, (txt, bg, fg) in enumerate(botones):
            r, c = divmod(i, 4)
            b = tk.Button(
                marco, text=txt, bg=bg, fg=fg, font=self.fuente_boton,
                relief="flat", bd=0, activebackground=bg,
                command=lambda t=txt: self.pulsar(t),
            )
            b.grid(row=r, column=c, sticky="nsew", padx=4, pady=4, ipady=10)

        for i in range(5):
            marco.rowconfigure(i, weight=1)
        for j in range(4):
            marco.columnconfigure(j, weight=1)

        root.bind("<Key>", self.tecla)

    def actualizar(self):
        self.display.config(text=self.expresion if self.expresion else "0")

    def pulsar(self, t):
        if t == "C":
            self.expresion = ""
        elif t == "⌫":
            self.expresion = self.expresion[:-1]
        elif t == "±":
            if self.expresion and self.expresion[0] == "-":
                self.expresion = self.expresion[1:]
            else:
                self.expresion = "-" + self.expresion
        elif t == "=":
            try:
                expr = self.expresion.replace("÷", "/").replace("×", "*").replace("%", "/100")
                resultado = eval(expr, {"__builtins__": {}}, {})
                self.expresion = str(resultado).rstrip("0").rstrip(".") if "." in str(resultado) else str(resultado)
            except Exception:
                self.expresion = "Error"
        else:
            if self.expresion == "Error":
                self.expresion = ""
            self.expresion += t
        self.actualizar()

    def tecla(self, evento):
        k = evento.char
        if k in "0123456789.+-*/":
            mapa = {"*": "×", "/": "÷"}
            self.pulsar(mapa.get(k, k))
        elif evento.keysym == "Return":
            self.pulsar("=")
        elif evento.keysym == "BackSpace":
            self.pulsar("⌫")
        elif evento.keysym == "Escape":
            self.pulsar("C")

if __name__ == "__main__":
    root = tk.Tk()
    Calculadora(root)
    root.mainloop()

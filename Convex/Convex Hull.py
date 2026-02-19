
import csv
from typing import List, Tuple
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog

Point = Tuple[float, float]


def leer_puntos_csv(ruta_csv: str) -> List[Point]:
    puntos: List[Point] = []
    with open(ruta_csv, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            x = float(row["x"])
            y = float(row["y"])
            puntos.append((x, y))
    return puntos


def punto_mas_izquierdo(puntos: List[Point]) -> int:
    idx = 0
    for i in range(1, len(puntos)):
        if puntos[i][0] < puntos[idx][0] or (
            puntos[i][0] == puntos[idx][0] and puntos[i][1] < puntos[idx][1]
        ):
            idx = i
    return idx


# TODO 1
def orientacion(a: Point, b: Point, c: Point) -> float:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def distancia2(a: Point, b: Point) -> float:
    dx = a[0] - b[0]
    dy = a[1] - b[1]
    return dx * dx + dy * dy


 # TODO 2
def convex_hull(puntos: List[Point]) -> List[Point]:
    if len(puntos) < 3:
        return puntos[:]

    hull: List[Point] = []

    start_idx = punto_mas_izquierdo(puntos)
    p_idx = start_idx

    while True:
        hull.append(puntos[p_idx])
        q_idx = (p_idx + 1) % len(puntos)

        for r_idx in range(len(puntos)):
            if r_idx == p_idx:
                continue

            o = orientacion(puntos[p_idx], puntos[q_idx], puntos[r_idx])

            if o > 0:
                q_idx = r_idx
            elif o == 0:
                if distancia2(puntos[p_idx], puntos[r_idx]) > distancia2(
                    puntos[p_idx], puntos[q_idx]
                ):
                    q_idx = r_idx

        p_idx = q_idx
        if p_idx == start_idx:
            break

    return hull


def dibujar(puntos: List[Point], hull: List[Point]):
    xs = [p[0] for p in puntos]
    ys = [p[1] for p in puntos]

    plt.figure()
    plt.scatter(xs, ys)

    if len(hull) >= 2:
        hx = [p[0] for p in hull] + [hull[0][0]]
        hy = [p[1] for p in hull] + [hull[0][1]]
        plt.plot(hx, hy)

    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Convex Hull")
    plt.show()


# GUI
def cargar_archivo():
    ruta = filedialog.askopenfilename(
        title="Selecciona archivo CSV",
        filetypes=[("CSV files", "*.csv")]
    )

    if not ruta:
        return

    puntos = leer_puntos_csv(ruta)
    hull = convex_hull(puntos)
    dibujar(puntos, hull)


def main():
    ventana = tk.Tk()
    ventana.title("Convex Hull")
    ventana.geometry("250x120")

    boton = tk.Button(
        ventana,
        text="Cargar CSV",
        command=cargar_archivo,
        height=2
    )

    boton.pack(expand=True)
    ventana.mainloop()


if __name__ == "__main__":
    main()


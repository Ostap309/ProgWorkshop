from tkinter import *
from math import sqrt

# Предустановленные размерности
H_COEF = sqrt(3) / 2
SIZE = 800
START_X = SIZE / 2
START_Y = SIZE * (1 - H_COEF) / 2
REC = 11
ALWAYS_UPDATE = True


# Функция поиска "нижних" вершин по координатам "верхней" вершины и длине стороны равностороннего треугольника
# find_ver(Float, Float, Float) -> ((Float, Float), (Float, Float))
def find_ver(x0, y0, a):
    y1 = y0 + H_COEF * a
    return (x0 - a / 2, y1), (x0 + a / 2, y1)


# Функция создания 3-х разноцветных треугольников Серпинского
# tricolor_serpinsky_tringle(Float, Float, Float, Int, String, String, String) -> None
def tricolor_serpinsky_tringle(x0, y0, a, rec, color1, color2, color3):
    sub_vertices = find_ver(x0, y0, a / 2)

    serpinsky_tringle(x0, y0, a / 2, rec, color1)
    serpinsky_tringle(sub_vertices[0][0], sub_vertices[0][1], a / 2, rec, color2)
    serpinsky_tringle(sub_vertices[1][0], sub_vertices[1][1], a / 2, rec, color3)


# Функция создания треугольника Серпинского
# serpinsky_tringle(Float, Float, Float, Int, String) -> None
def serpinsky_tringle(x0, y0, a, rec, color):
    if rec == 0:
        return 0
    other_vertices = find_ver(x0, y0, a)
    sub_vertices = find_ver(x0, y0, a / 2)
    canvas.create_polygon((x0, y0), other_vertices[0], other_vertices[1], outline=color, width=0.2)

    if ALWAYS_UPDATE:
        root.update()

    serpinsky_tringle(x0, y0, a / 2, rec - 1, color)
    serpinsky_tringle(sub_vertices[0][0], sub_vertices[0][1], a / 2, rec - 1, color)
    serpinsky_tringle(sub_vertices[1][0], sub_vertices[1][1], a / 2, rec - 1, color)


# Создаём холст
root = Tk()
canvas = Canvas(root, width=SIZE, height=SIZE, bg='black')
canvas.pack()

tricolor_serpinsky_tringle(START_X, START_Y, SIZE, REC, "#FF00FF", "#00FFFF", "#FFFF00")

root.update()
root.mainloop()

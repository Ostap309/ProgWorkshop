from tkinter import *
from math import sqrt

H_COEF = sqrt(3) / 2
SIZE = 800
START_X = SIZE / 2
START_Y = SIZE * (1 - H_COEF) / 2
REC = 2


def find_ver(x0, y0,
             a):  # Поиск "нижних" вершин по координатам "верхней" вершины и длине стороны равностороннего треугольника
    y1 = y0 + H_COEF * a
    return (x0 - a / 2, y1), (x0 + a / 2, y1)


def tricolor_serpinsky_tringle(func):
    def wrapper(x0, y0, a, rec, color1, color2=None, color3=None):
        sub_vertices = find_ver(x0, y0, a / 2)

        func(x0, y0, a / 2, rec, color1)
        func(sub_vertices[0][0], sub_vertices[0][1], a / 2, rec, color2)
        func(sub_vertices[1][0], sub_vertices[1][1], a / 2, rec, color3)

    return wrapper


@tricolor_serpinsky_tringle
def serpinsky_tringle(x0, y0, a, rec, color):
    if rec == 0:
        return 0
    other_vertices = find_ver(x0, y0, a)
    sub_vertices = find_ver(x0, y0, a / 2)
    canvas.create_polygon((x0, y0), other_vertices[0], other_vertices[1], outline=color, width=0.2)
    root.update()

    serpinsky_tringle(x0, y0, a, rec - 1, color)
    serpinsky_tringle(sub_vertices[0][0], sub_vertices[0][1], a, rec - 1, color)
    serpinsky_tringle(sub_vertices[1][0], sub_vertices[1][1], a, rec - 1, color)


size = SIZE
root = Tk()
canvas = Canvas(root, width=size, height=size, bg='black')
canvas.pack()

serpinsky_tringle(START_X, START_Y, SIZE, REC, "#FF00FF", "#00FFFF", "#FFFF00")

root.update()
root.mainloop()

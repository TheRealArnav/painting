from tkinter import*
from tkinter.colorchooser import*





class paint():
    def __init__(self):
        self.root = Tk()
        self.root.geometry("500x600")
        self.pen = Button(self.root, text = "Pen", bg = "white", fg = "Black")
        self.pen.place(x = 50, y = 50)
        self.brush = Button(self.root, text = "Brush", bg = "white", fg = "black")
        self.brush.place(x = 100, y = 50)
        self.color = Button(self.root, text = "Color", bg = "white", fg = "black")
        self.color.place(x = 150, y = 50)
        self.eraser = Button(self.root, text = "Eraser", bg = "white", fg = "black")
        self.eraser.place(x = 200, y  = 50)
        self.slider = Scale(self.root, from_= 1, to=10, orient= HORIZONTAL)
        self.slider.place(x = 250, y = 50)
        self.canvas = Canvas(self.root, bg = "white", width=500, height=800)
        self.canvas.place(x = 0, y = 100)

        self.root.mainloop()

Paint = paint()
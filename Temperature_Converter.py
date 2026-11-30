from tkinter import *
window = Tk()
window.title("Temperature Converter")
window.geometry("400x400")
window.config(background = "green")

#FUNCTION:

def convert():
    c = ent.get()
    if c.replace(".","",1).isdigit():
        c = float(c)
        f = ((1.8*c)+32)
        lbl_2.config(text = "Temperature in Fahrenheit: "+str(f))

title = Label(window,text = "Celsius -> Fahrenheit")
title.place(x = 150, y = 50)
lbl_1 = Label(window,text="Enter temperature in celsius: ")
lbl_1.place(x = 10, y= 100)
lbl_2 = Label(window,text = "Temperature in Fahrenheit: ",bg = "green")
lbl_2.place(x=10,y=150)
ent = Entry(window,width = 20)
ent.place(x=200,y=100)
bt = Button(window,text="Convert",command = convert)
bt.place(x = 175,y=200)
window.mainloop()
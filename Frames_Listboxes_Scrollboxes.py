from tkinter import *
window = Tk()
window.title("Frames, Listboxes and Scrollboxes")
window.geometry("500x500")
window.config(background="light grey")

lbl = Label(window,text="Chocos and Ice Creams")
lbl.pack()
frame = Frame(window)
frame.pack(side="top")
b1 = Button(frame,text = "Mint Choc Chip")
b1.pack(side ="left")
b2 = Button(frame,text = "Chocalate")
b2.pack(side = "left")
b3 = Button(frame,text="Vanilla")
b3.pack(side = "right")
b4 = Button(frame,text="Strawberry")
b4.pack(side = "right")

sb1 = Scrollbar(window)
sb1.pack(side="right",fill=Y)#fill = Y, indicates we want to fit in the scrollbar vertically according to the Y-AXIS.

lb1 = Listbox(window,height=5,yscrollcommand=sb1.set)
lb1.insert(1,"nachos")
lb1.insert(2,"pizza")
lb1.insert(3,"pasta")
lb1.insert(4,"wrap")
lb1.insert(5,"biryani")
lb1.pack(side="left",fill = BOTH)#X fills up whole X space, Y fills up whole Y SPACE, BOTH fills up whole X and Y space.
sb1.config(command=lb1.yview)

window.mainloop()
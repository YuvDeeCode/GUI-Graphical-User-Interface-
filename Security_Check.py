from tkinter import *
window = Tk()
window.title("Security Check")
window.geometry("400x200")
window.config(background = "light grey")

lbl = Label(window,text = "Enter PIN Code",bg = "light grey")
lbl.place(x=150,y=50)
check = Entry(window,width = 20,show = "#",bd=5)
check.place(x=135,y=100)
window.mainloop()
from tkinter import *
from datetime import date

root = Tk()
root.title('greetings')
root.geometry('400x300')

lbl = Label(text = "AuRa FaRmInG",fg = "blue",bg = "yellow",height = 4,width = 20)
name_lbl = Label(text = "Enter Your Name")
name_entry = Entry()

def display():
    name = name_entry.get()

    global Message
    Message= " Auraaura Farming Welcomes You \n Todays date is : "
    greet = "hello "+ name + "\n"

    text_box.insert(END,Message)
    text_box.insert(END,greet)
    text_box.insert(END,date.today())

text_box = Text(height=3)

btn = Button(text = "CLICK HERE" 
"",command = display,height = 1 , bg = "blue",fg = 'white')

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

root.mainloop()
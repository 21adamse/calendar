import tkinter as tk
from tkinter import *
from tkinter import messagebox
import calendar

def showcalender():
    try: 
        year = int(enteryearentry.get())
        calendarcontent = calendar.calendar(year)
        #Creating a top window
        calendarwindow = Toplevel(window)
        calendarwindow.title("Calendar "+str(year))
        textarea = Text(calendarwindow)
        textarea.insert(END,calendarcontent)
        textarea.pack()
        
    except:
        messagebox.showerror("Error","Enter a valid year")

window=tk.Tk()
window.title("Calender")
window.geometry("420x300")

calenderlabel = tk.Label(window,text="CALENDER",bg="grey",font=("times new roman",40),width=14)
calenderlabel.place(x=0,y=0)

enteryearlabel = tk.Label(window,text="Enter Year",bg="lime",font=("comic sans",15),width=10)
enteryearlabel.place(x=150,y=67)

enteryearentry = tk.Entry(window,width=18,font=("calibri",25),bd=8,relief=tk.GROOVE)
enteryearentry.place(x=50,y=100)

showcalenderbutton = tk.Button(window,width=15,text="Show Calender",font=("comic sans",15),bg="red",command=showcalender)
showcalenderbutton.place(x=115,y=160)

exitbutton = tk.Button(window,width=5,text="Exit",font=("comic sans",15),bg="red",command=window.destroy)
exitbutton.place(x=170,y=200)

window.mainloop()
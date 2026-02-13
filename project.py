from tkinter import *
from datetime import date

window = Tk()
window.title("login window")
window.geometry("300x300")

frame = Frame(master=window, height= 350, width=400)

#labels
lbl1 = Label(frame, text="Date", bg="#ec8080", fg="white", width=12)
lbl2 = Label(frame, text="Month", bg="#4f869e", fg="white", width=12)
lbl3 = Label(frame, text="Year", bg="#558e6a", fg="white", width=12)
lbl_result = Label(frame, text="", bg="white", fg="black", width=12)
#entry/text boxes

date_entry = Entry(frame)
month_entry = Entry(frame)
year_entry = Entry(frame)

def display():
    day = int(date_entry.get())
    month = int(month_entry.get())
    year = int(year_entry.get())
    birthdate = date(year, month, day)
    today = date.today()
    age_year = today.year - birthdate.year
    lbl_result.config(text=f"Your age is: {age_year} ")



btn = Button(text="Create New Account", command= display, bg="#361919", fg="white")

frame.place(x=20, y=0)
lbl1.place(x=20, y=20)
date_entry.place(x=150, y=20)
lbl2.place(x=20,y=80)
month_entry.place(x=150, y=80)
lbl3.place(x=20, y=140)
year_entry.place(x=150, y=140)
btn.place(x=130, y=210)
lbl_result.place(y=250)

window.mainloop()
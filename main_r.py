from tkinter import *

window = Tk()
window.title("Mile to KM Converter")
window.minsize(width=500, height= 300)
window.config(padx=20, pady=20)

mile_entry = Entry(width=10)
mile_entry.insert(END, string="0")
mile_entry.pack()

kilo_entry = Entry(width=10)
kilo_entry.insert(END, string="0")
kilo_entry.pack()



label_1 = Label(text="I am first label", font=("Arial", 24, "bold"))
label_1.pack()

label_2 = Label(text="I am second label", font=("Arial", 24, "bold"))
label_2.pack()

label_3 = Label(text="I am third label", font=("Arial", 24, "bold"))
label_3.pack()
# my_label.grid(row= 0, column= 0)

button = Button(text="Click me")
button.pack()
# button.grid(row=1, column= 1)





window.mainloop()
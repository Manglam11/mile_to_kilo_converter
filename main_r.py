from tkinter import *


window = Tk()
window.title("Mile to KM Converter")
window.minsize(width=500, height= 300)
window.config(padx=150, pady=90)

# var = StringVar()


mile_entry = Entry(width=10)
mile_entry.insert(END, string="0")
mile_entry.grid(row=0, column=1)


kilo_entry = Entry(width=10)
kilo_entry.insert(END, string="0")
kilo_entry.grid(row=1, column=1)


label_1 = Label(text="Miles", font=("Arial", 12))
label_1.grid(row=0, column=2)
label_1.config(padx=5, pady=5)

label_2 = Label(text="is equal to", font=("Arial", 12))
label_2.grid(row=1, column=0)
label_2.config(padx=5, pady=5)


label_3 = Label(text="Km", font=("Arial", 12))
label_3.grid(row=1, column=2)
label_3.config(padx=5, pady=5)

# my_label.grid(row= 0, column= 0)

def mile_to_kilo_convert():
    mile_entry_int_value = int(mile_entry.get())
    kilo_value = mile_entry_int_value * 1.60934
    kilo_value = str(round(kilo_value))
    kilo_entry.insert(0, kilo_value)
    # return kilo_value


button = Button(text="Calculate", command= mile_to_kilo_convert)
# kilo_entry.insert(END, string= mile_to_kilo_convert)
button.grid(row=2, column=1)
# button.grid(row=1, column= 1)





window.mainloop()
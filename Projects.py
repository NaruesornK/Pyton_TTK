import tkinter as tk
from tkinter import ttk

mode =1 

window = tk.Tk()  

window.title("แปลงค่าเงิน THB-USD ")
window.geometry('220x360')
tk.Label(window,text = "1 USD = 32 Baht " ,font=("TH sarabun", 20),fg="White", bg="grey").grid()

lbl1 = tk.Label(window,text ="Baht" ,font=("TH sarabun", 20),fg="Blue")
lbl1.grid()
txt = tk.Entry(window, width=10,font=("TH Sarabun New", 20))
txt.grid(pady=10, ipady=5)

def mode_():
    global mode
    if mode ==1:
        mode = 2
        lbl1.configure(text ="USD" ,font=("TH sarabun", 20),fg="Red")
        btn1.configure(text=("USD To Baht"), command=mode_ , font=("TH sarabun", 16),fg="Red")
    else:
        mode = 1
        lbl1.configure(text ="Baht" ,font=("TH sarabun", 20),fg="Blue")
        btn1.configure(text=("Baht To USD"), command=mode_ , font=("TH sarabun", 16),fg="blue")

def THB_to_USD():
    if  mode == 1:
        USD = float(txt.get()) / 32         
        USD_lbl.configure(text=f"USD = {USD:.2f}",fg="Red" )
    else: 
        bath = float(txt.get()) * 32         
        USD_lbl.configure(text=f"bath = {bath:.2f}",fg="Blue" )


btn = tk.Button(window,text=("แปลงค่าเงิน"), command=THB_to_USD) .grid()

USD_lbl = tk.Label(window, text="", font=("TH sarabun", 20), fg="Blue")
USD_lbl.grid()

    
btn1 = tk.Button(window,text=("Baht To USD"), command=mode_ , font=("TH sarabun", 16),fg="blue") 
btn1.grid(pady=70,ipadx=20, ipady=10)

window.mainloop()

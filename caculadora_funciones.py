import tkinter as tk

ventana = tk.Tk()
ventana.geometry('300x450')# no puede haber espacio en medio de los caracter numericos y 
#el caracter separador  
ventana.title('D&A')
ventana.configure(background = 'white')

pantalla = tk.Entry(ventana, text = 'texto', font = ('Arial', 20), border = 0, justify = 'right', background= 'white')
pantalla.grid(row = 2, column = 0, sticky = 'nsew')



ventana.mainloop()
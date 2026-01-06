from tkinter import *


janelaprincipal = Tk()

texto = Label(master= janelaprincipal, text="Minha Janela Exibida")#para exibir o texto
texto.place(x = 50, y = 100)#o local onde quero o texto
janelaprincipal.mainloop()#precisa ter o mainloop para a janela ficar aberta

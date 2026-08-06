#Fazer uma calculadora executavel.

#janela principal
import tkinter as tk
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("350x350")
janela.mainloop()

#tela
visor = tk.Entry(
    janela,
    font=("Arial", 24),
    justify="right",
)

visor.pack(pady=10, padx=10, fill="x")

#botões
botão = tk.Button(
    janela,
    text="7",
    font=("Arial", 20),
)

botao.pack()

def clicar(número):
    visor.insert(tk.END, número)
#criar uma caulculadora simples em python
import tkinter as tk
#funções
def clicar(valor):
    visor.insert(tk.END, valor)

def limpar():
    visor.delete(0, tk.END)

def calcular():
    try:
        expressao = visor.get()
        resultado = eval(expressao)

        visor.delete(0, tk.END)
        visor.insert(0, resultado) 

    except:
        visor.delete(0, tk.END)
        visor.insert(0, "Erro")

#janela
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("320x500")
janela.resizable(False, False)

#tela
visor = tk.Entry(
    janela,
    font=("Arial", 24),
    bd=8,
    relief="sunken",
    justify="right",
)
visor.insert(0, "")

visor.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

#botões
botoes = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
    ('Clear',5,0)
]

for (texto, linha, coluna) in botoes:
    if texto == '=':
        botao = tk.Button(
            janela,
            text=texto,
            font=("Arial", 18),
            bd=4,
            width=4,
            height=2,
            relief="raised",
            command=calcular
        )
    elif texto == 'CLEAR':
        botao = tk.Button(
            janela,
            text=texto,
            font=("Arial", 18),
            bd=4,
            width=4,
            height=2,
            relief="raised",
            command=limpar
        )
    else:
        botao = tk.Button(
            janela,
            text=texto,
            font=("Arial", 18),
            bd=4,
            width=4,
            height=2,
            relief="raised",
            command=lambda valor=texto: clicar(valor)
        )

    botao.grid(row=linha, column=coluna, padx=5, pady=5, sticky="nsew")

# Ajustar o tamanho das linhas e colunas
for i in range(6):
    janela.grid_rowconfigure(i, weight=2)
for i in range(4):
    janela.grid_columnconfigure(i, weight=2)


#executar a janela
    janela.mainloop()
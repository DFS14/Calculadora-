import tkinter as tk

# Criando a janela principal
root = tk.Tk()
root.title("Calculadora")

# Campo de entrada
entry = tk.Entry(root, width=30, font=("Arial", 16), justify="right")
entry.grid(row=0, column=0, columnspan=4)

# Função para adicionar números e operadores ao campo de entrada
def press(value):
    entry.insert(tk.END, value)

# Função para calcular o resultado
def calculate():
    try:
        result = eval(entry.get())  # Avalia a expressão matemática
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Erro")

# Função para limpar a entrada
def clear():
    entry.delete(0, tk.END)

# Lista de botões
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
]

# Criando os botões da calculadora
for text, row, col in buttons:
    if text == "=":
        button = tk.Button(root, text=text, width=5, height=2, command=calculate)
    else:
        button = tk.Button(root, text=text, width=5, height=2, command=lambda t=text: press(t))
    button.grid(row=row, column=col, padx=5, pady=5)

# Botão de limpar
clear_button = tk.Button(root, text="C", width=5, height=2, command=clear)
clear_button.grid(row=5, column=0, columnspan=4, pady=5)

# Iniciando o loop da interface gráfica
root.mainloop()


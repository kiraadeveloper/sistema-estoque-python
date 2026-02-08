import pandas as pd
import tkinter as tk
from tkinter import messagebox
from reportlab.platypus import SimpleDocTemplate, Table, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
import matplotlib.pyplot as plt

ARQUIVO = "estoque.xlsx"

USUARIO = "admin"
SENHA = "1234"

# ---------- FUNÇÕES ----------

def carregar_dados():
    df = pd.read_excel(ARQUIVO, sheet_name=0)
    df.columns = df.columns.str.strip()
    return df

def salvar_dados(df):
    df.to_excel(ARQUIVO, index=False)

def adicionar_produto():
    try:
        produto = entrada_produto.get()
        quantidade = int(entrada_qtd.get())
        minimo = int(entrada_min.get())

        df = carregar_dados()

        novo = pd.DataFrame({
            "Produto":[produto],
            "Quantidade":[quantidade],
            "Mínimo":[minimo]
        })

        df = pd.concat([df, novo], ignore_index=True)
        salvar_dados(df)

        messagebox.showinfo("Sucesso","Produto adicionado!")

    except Exception as e:
        messagebox.showerror("Erro",str(e))

def gerar_relatorio():
    try:
        df = carregar_dados()
        alertas = df[df["Quantidade"] < df["Mínimo"]]

        resultado_texto.delete(1.0, tk.END)

        if alertas.empty:
            resultado_texto.insert(tk.END,"✅ Estoque OK\n")
        else:
            for _, row in alertas.iterrows():
                resultado_texto.insert(
                    tk.END,
                    f"{row['Produto']} - {row['Quantidade']} / Min {row['Mínimo']}\n"
                )

        pdf = SimpleDocTemplate("relatorio_estoque.pdf", pagesize=A4)
        styles = getSampleStyleSheet()
        conteudo = []

        conteudo.append(Paragraph("Relatório de Estoque",styles["Title"]))
        conteudo.append(Spacer(1,12))

        if not alertas.empty:
            tabela = [["Produto","Quantidade","Mínimo"]] + alertas[
                ["Produto","Quantidade","Mínimo"]
            ].values.tolist()
            conteudo.append(Table(tabela))
        else:
            conteudo.append(Paragraph("Estoque OK",styles["Normal"]))

        pdf.build(conteudo)

        messagebox.showinfo("PDF","Relatório gerado!")

    except Exception as e:
        messagebox.showerror("Erro",str(e))

def gerar_grafico():
    try:
        df = carregar_dados()
        plt.figure()
        plt.bar(df["Produto"], df["Quantidade"])
        plt.title("Estoque Atual")
        plt.show()
    except Exception as e:
        messagebox.showerror("Erro",str(e))

# ---------- SISTEMA PRINCIPAL ----------

def abrir_sistema():
    global entrada_produto, entrada_qtd, entrada_min, resultado_texto

    janela = tk.Tk()
    janela.title("Sistema de Estoque Empresarial")
    janela.geometry("600x500")

    tk.Label(janela,text="Produto").pack()
    entrada_produto = tk.Entry(janela)
    entrada_produto.pack()

    tk.Label(janela,text="Quantidade").pack()
    entrada_qtd = tk.Entry(janela)
    entrada_qtd.pack()

    tk.Label(janela,text="Mínimo").pack()
    entrada_min = tk.Entry(janela)
    entrada_min.pack()

    tk.Button(janela,text="Adicionar Produto",command=adicionar_produto).pack(pady=5)
    tk.Button(janela,text="Gerar Relatório PDF",command=gerar_relatorio).pack(pady=5)
    tk.Button(janela,text="Mostrar Gráfico",command=gerar_grafico).pack(pady=5)

    resultado_texto = tk.Text(janela,height=12,width=70)
    resultado_texto.pack(pady=10)

    janela.mainloop()

# ---------- LOGIN ----------

def verificar_login():
    user = entrada_user.get()
    senha = entrada_senha.get()

    if user == USUARIO and senha == SENHA:
        tela_login.destroy()
        abrir_sistema()
    else:
        messagebox.showerror("Erro","Usuário ou senha inválidos")

tela_login = tk.Tk()
tela_login.title("Login do Sistema")
tela_login.geometry("300x200")

tk.Label(tela_login,text="Usuário").pack()
entrada_user = tk.Entry(tela_login)
entrada_user.pack()

tk.Label(tela_login,text="Senha").pack()
entrada_senha = tk.Entry(tela_login, show="*")
entrada_senha.pack()

tk.Button(tela_login,text="Entrar",command=verificar_login).pack(pady=10)

tela_login.mainloop()

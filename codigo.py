# pandas -> ferramenta do python para trabalhar com base de dados
# openpyxl -> integra o python com o excel
# Passo a passo do projeto
# Passo 1: pegar cada base de dados - ok
# Passo 2: PAra cada base de dados - ok
    # Calcular o faturamento total (somar todos os valores da coluna de vendas)
#passo 3: Criar um ranking com o faturamento total de todas as lojas
# passo 4: enviar por e-mail esse ranking para a diretoria

import pandas as pd   
import os    # os -> biblioteca do python para trabalhar com arquivos do sistema operacional

# como pegar a lista de cidades se não criar manualmente
lista_arquivos = os.listdir() # lista todos os arquivos do diretório
lista_cidades2 = []
for arquivo in lista_arquivos:
    if ".xlsx" in arquivo:
        nome_cidade = arquivo.replace("Loja ", "").replace(".xlsx", "")
        lista_cidades2.append(nome_cidade)
print(lista_cidades2)
# fim de como pegar a lista de cidades


lista_cidades = ["BH","DF","Manaus","Rio","Salvador","SP"]

faturamentos = {}
# ex de faturamentos = {"BH": 1000, "DF": 2000, "Manaus": 3000, "Rio": 4000, "Salvador": 5000, "SP": 6000}

for cidade in lista_cidades:
    vendas_df = pd.read_excel(f"Loja {cidade}.xlsx") # df = dataframe, tabela do pandas
    vendas_df["Vendas"]
    faturamento_cidade = sum(vendas_df["Vendas"])
    faturamentos[cidade] = faturamento_cidade

print(faturamentos)

# transformar o dicionario em uma tabela e ordenar a tabela
# pandas ->
# colunas = columns
# linhas = index

ranking_df = pd.DataFrame.from_dict(faturamentos, orient="index", columns=["vendas"])     #from_dict -> transforma um dicionario em uma tabela
                                          #from_records -> transforma uma lista de dicionarios em uma tabela

# sort_values -> ordena a tabela, ascending=True -> crescente
# ascensing=False -> decrescente
ranking_df = ranking_df.sort_values(by="vendas", ascending=False)
ranking_df = ranking_df.map("R${:,.2f}".format) # formata os valores da coluna vendas para o formato monetario brasileiro
print(ranking_df)

mensagem = f"""
Prezados, segue em anexo o relatorio do ranking de vendas das lojas:
Ranking:

{ranking_df.to_string().replace(" ", "-")}

Qualquer duvida estou a disposição.
att.
Thigas
"""
print(mensagem)

# como enviar pro e-mail
# 4 formas
# todos são bibliotecas do python
# yagmail ->  a mais direta e simples
# smtplib -> Não e tao direto, mas e bem personalizavel
# pyautogui -> automação por RPA, so uso em automação que ja sao RPA
# outlook -> uso quando a empresa usa outlook

import yagmail
from senha import senha_email

# SMTP -> protocolo que os e-mails usam para se comunicar
usuario = yagmail.SMTP("uchoathiago221@gmail.com", senha_email)

usuario.send(
    to="uchoathiago47@gmail.com",
    subject="ranking das lojas",
    contents=mensagem
)

# em projetos assim e interessante deixar a formatação numerica por ultimo
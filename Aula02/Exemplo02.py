import pandas as pd 
import os

os.system('cls')

df_planilhas_custos = pd.read_csv('planilha_de_custos.csv')

print('\n Dados Obtidos')
print(100*'=')
print(df_planilhas_custos.head())
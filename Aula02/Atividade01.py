import pandas as pd 

df_roupas = pd.read_excel('vendas_roupas.xlsx')

#Quantidade Total de peças Vendidas

print('\n Total de unidades vendidas') 

print(45 * '=') 

print(df_roupas['Unidades Vendidas'].sum()) #soma

# Média dos Preços dos Produtos

print('\n Média dos preços') 

print(45 * '=') 

media_precos = df_roupas['Preço por Unidade (R$)'].mean()  

print(f'Média: {media_precos}')


# Maior Faturamento

print(df_roupas.head(10)) 


print('\n Produto com Maior Faturamento') 

print(45 * '=') 

print(df_roupas.loc[df_roupas['Faturamento Total (R$)'].idxmax(), 'Produto']) 

print(df_roupas['Faturamento Total (R$)'].max())

# Menor Faturamento !

print('\n Produto com Menor Faturamento') 

print(45 * '=') 

print(df_roupas.loc[df_roupas['Faturamento Total (R$)'].idxmin(), 'Produto']) 

print(df_roupas['Faturamento Total (R$)'].min()) 

# Produtos com nível de satisfação baixo. 

print('\n Produtos com nível de satisfação baixo')

print(45 * '=')

print(df_roupas[df_roupas['Satisfação'] == 'Baixo'])


# Produtos com faturamento acima da média. 

print('\n Produtos acima da média') 

print(45 * '=') 

media = df_roupas['Faturamento Total (R$)'].mean() 

print(df_roupas[df_roupas['Faturamento Total (R$)']>= media]) 

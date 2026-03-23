#Formatação de arquivo para uso do projeto

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.pyplot import viridis
from adjustText import adjust_text

#Base de dados
df = pd.read_csv('winemag-data-130k-v2.csv')

#Tratando dos dados

# --------- Colunas a descartar ---------
df = df.drop(columns=['region_2', 'taster_twitter_handle','designation'])

# --------- Percentual de dados faltantes ---------
percentual_faltante = df.isnull().sum() / len(df) * 100
print(percentual_faltante.sort_values(ascending=False))

# --------- Tratamento das colunas númericas ---------
df['price_missing'] = df['price'].isnull()

# --------- Tratamento de colunas categóricas ---------
df['region_1'].fillna('Desconhecido', inplace = True)
df['taster_name'].fillna('Não informado', inplace=True)
df['province'].fillna('Não informada', inplace=True)
df['variety'].fillna('Não informada', inplace=True)

#Questionário
#Países com mais vinhos e Média de pontos por país:
#Top países por número de vinhos
top_paises = df['country'].value_counts().head(10)
'''
plt.figure(figsize=(10, 5))
cores = sns.color_palette('viridis',len(top_paises))
sns.barplot(x = top_paises.index, y = top_paises.values, palette= cores )
plt.title('Top 10 países com maior número de Vinhos e suas médias por pontos',
          fontsize = 12, weight = 'bold')
sns.despine(left=False, bottom=False, right=True, top=True)
plt.xlabel('País')
plt.ylabel('Número de vinhos')
plt.show()

df_top = df[df['country'].isin(top_paises.index)]

#Segundo gráfico média de pontos
pontuacao_media = df_top.groupby('country')['points'].mean().sort_values(ascending=False).head(10)
pontuacao_ordenada = pontuacao_media.reindex(top_paises.index)
plt.figure(figsize=(10,5))
sns.lineplot(x =pontuacao_ordenada.index , y = pontuacao_ordenada.values, color='purple')
sns.scatterplot(x =pontuacao_ordenada.index , y = pontuacao_ordenada.values, color='purple',s=100, legend=False)
for x, y in zip(pontuacao_ordenada.index,pontuacao_ordenada.values):
    plt.text(x, y, round(y, 2), ha = 'center', va = 'bottom')
plt.xlabel('País')
plt.ylabel('Média de pontos')
plt.show()


#Terceiro gráfico com a correlação de pontos x preços
df['price'] = pd.to_numeric(df['price'], errors='coerce')
df['points'] = pd.to_numeric(df['points'], errors='coerce')

#Remoção de linhas com price ou points ausentes
df_correcao = df.dropna(subset=['price', 'points'])

correlacao = df_correcao['price'].corr(df_correcao['points'])
print(f'A correlação do preço e os pontos dos vinhos: {correlacao:.3f} ')

plt.figure(figsize=(8,5))
sns.scatterplot(data=df_correcao, x = 'price', y = 'points', alpha=0.5, palette='viridis')
sns.despine(left=False, bottom=False, right=True, top=True)
plt.xlabel('Preço')
plt.ylabel('Pontos')
plt.title(f'Correlação de preços por pontos dos vinhos = {correlacao:.2f}')
plt.xlim(0, df_correcao['price'].quantile(0.95)) #0.95 para cortar valores muito altos para melhor visualização
plt.savefig('grafico_correlacao.png',
            dpi=300, bbox_inches='tight')
plt.show()

#linha de tendência
plt.figure(figsize=(8,5))
sns.regplot(data=df_correcao, x = 'price', y = 'points', scatter_kws = {'alpha':0.3}, line_kws={'color': 'red'})
sns.despine(left=False, bottom=False, right=True, top=True)
plt.xlabel('Preço')
plt.ylabel('Pontos')
plt.title(f'Linha de tendência de preços por pontos dos vinhos = {correlacao:.2f}')
plt.xlim(0, df_correcao['price'].quantile(0.95))
plt.savefig('linha_tendencia.png',
            dpi=300, bbox_inches='tight')
plt.show()

'''
#Quarto Gráfico com a variedade de vinhos:
top_variedades = df['variety'].value_counts().head(10).index
df_top = df[df['variety'].isin(top_variedades)].copy()

#Número de vinhos por variedade
plt.figure(figsize=(12,6))
sns.countplot(y = 'variety', data=df_top, order=top_variedades, palette='viridis')
sns.despine(left=False, bottom=False, right=True, top=True)
plt.title('Variedades de uvas mais frequentes')
plt.xlabel('Número de Vinhos')
plt.ylabel('Variedade')
plt.tight_layout()
plt.show()
'''
limite = df_top['price'].quantile(0.95)
df_filtrado = df_top[df_top['price'] <= limite]

#Quinto gráfico com outliers de preço por país
#Gráfico de violino
df_top_paises = df[df['country'].isin(top_paises)].copy()
plt.figure(figsize=(12,6))
sns.violinplot(data= df_top_paises, x =df_filtrado['price'], y = 'country',
               order=top_paises,palette='viridis',cut=0,scale='width', inner='quartile', bw=0.3)
sns.despine(left=False, bottom=False, right=True, top=True)
plt.title('Distribuição dos preços dos vinhos nos 10 países com mais vinhos')
plt.xscale('log')
plt.xlabel('Preço')
plt.ylabel('País')
plt.tight_layout()
plt.show()

#Sexto gráfico variedade(uva) x preço
plt.figure(figsize=(12,6))
sns.boxplot(data=df_filtrado, x = 'price' , y = 'variety', palette='viridis')
sns.despine(left=False, bottom=False, right=True, top=True)
plt.title('Distribuição dos preços por variedade de Uva')
plt.xlabel('Preço')
plt.ylabel('Varidade de Uva')
plt.xticks(rotation = 45) #Gira os nomes para não cortar
plt.tight_layout()
plt.show()

#Relação custo-benefício
plt.figure(figsize = (10,6))
sns.scatterplot(data = df_filtrado, x = 'price', y = 'points', alpha = 0.5,
                palette='viridis',hue= 'country', legend=False)
sns.despine(left=False, bottom=False, right=True, top=True)
plt.xscale('log')
plt.title('Relação de Custo-Benefício dos Vinhos (Preço x Pontuação)')
plt.xlabel('Preço')
plt.ylabel('Pontuação')
plt.savefig('grafico_custo-beneficio.png',
            dpi=300, bbox_inches='tight')
plt.tight_layout()
plt.show()
'''
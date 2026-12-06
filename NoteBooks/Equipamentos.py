import pandas as pd

df = pd.read_excel('02_Equipamento_Utlizado_para_Acessar_a_Internet.xlsx')

print('DIMENSÕES DA TABELA:')
print(df.shape)

print('\nNOMES DAS COLUNAS:')
print(df.columns.tolist())

print('\nINFORMAÇÕES DOS DADOS:')
df.info()

print('\nVALORES AUSENTES:')
print(df.isnull().sum())

print('\nESTATÍSTICAS:')
print(df.describe())

#valores nulos
print('Total de valores nulos:', df.isnull().sum().sum())

# Contar duplicadas antes da remoção
print('Duplicadas antes:', df.duplicated().sum())

# Remover linhas duplicadas
df = df.drop_duplicates()

# Contar duplicadas depois da remoção
print('Duplicadas depois:', df.duplicated().sum())

# Mostrar tabela tratada
print(df.to_string())

tabelas = pd.read_excel(
    '02_Equipamento_Utlizado_para_Acessar_a_Internet.xlsx',
    sheet_name=[2, 3],
    engine='openpyxl'
)

for nome, df in tabelas.items():
    print('\nABA:', nome)
    print('Dimensões:', df.shape)
    print('Colunas:', df.columns.tolist())
    print(df.head(10))

df_2015 = list(tabelas.values())[0]

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', 200)

print(df_2015.to_string())

# Primeira aba: tabela de equipamentos utilizados
df_2015 = list(tabelas.values())[0]

regioes = [
    'Brasil',
    'Norte',
    'Nordeste',
    'Sudeste',
    'Sul',
    'Centro-Oeste'
]

equipamentos = [
    'Microcomputador',
    'Telefone móvel celular ou tablet',
    'Telefone móvel celular',
    'Tablet',
    'Televisão',
    'Outro equipamento'
]

dados = []

equipamento_atual = 'Todos os equipamentos'

for i in range(4, 27):

    nome = df_2015.iloc[i, 0]

    if pd.isna(nome):
        continue

    nome = str(nome).strip()

    # Identificar o equipamento
    if nome in equipamentos:
        equipamento_atual = nome
        continue

    # Primeira tabela: valores absolutos
    for j, regiao in enumerate(regioes):

        valor = pd.to_numeric(
            df_2015.iloc[i, j + 1],
            errors='coerce'
        )

        if pd.notna(valor):
            dados.append({
                'Ano': 2015,
                'Região': regiao,
                'Equipamento': equipamento_atual,
                'Situação': nome,
                'Indicador': 'Quantidade (mil pessoas)',
                'Valor': valor
            })

    # Segunda tabela: percentuais
    for j, regiao in enumerate(regioes):

        valor = pd.to_numeric(
            df_2015.iloc[i, j + 8],
            errors='coerce'
        )

        if pd.notna(valor):
            dados.append({
                'Ano': 2015,
                'Região': regiao,
                'Equipamento': equipamento_atual,
                'Situação': nome,
                'Indicador': 'Percentual (%)',
                'Valor': valor
            })

# Criar DataFrame final
df_final = pd.DataFrame(dados)

print(df_final.head(20))
print('\nDimensões:', df_final.shape)
print('\nValores ausentes:')
print(df_final.isnull().sum())

# Exportar CSV
df_final.to_csv(
    'internet_equipamentos_2015.csv',
    index=False,
    encoding='utf-8-sig'
)

# Exportar dados tratados para Excel
df_final.to_excel(
    'internet_equipamentos_2015.xlsx',
    index=False,
    sheet_name='Equipamentos',
    engine='openpyxl'
)

print('Arquivo Excel exportado com sucesso!')
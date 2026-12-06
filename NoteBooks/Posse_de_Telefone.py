import pandas as pd

df = pd.read_excel('03_Posse_de_Telefone_Movel_Celular.xlsx')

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
    '03_Posse_de_Telefone_Movel_Celular.xlsx',
    sheet_name=None,
    engine='openpyxl'
)

for nome, df in tabelas.items():
    print('\nABA:', nome)
    print('Dimensões:', df.shape)
    print('Colunas:', df.columns.tolist())

tabelas = pd.read_excel(
    '03_Posse_de_Telefone_Movel_Celular.xlsx',
    sheet_name=[2, 3],
    engine='openpyxl'
)

for nome, df in tabelas.items():
    print('\nABA:', nome)
    print('Dimensões:', df.shape)
    print('Colunas:', df.columns.tolist())
    print(df.head(5))

df_2015 = list(tabelas.values())[0]

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', 200)

print(df_2015.to_string())

arquivo = '03_Posse_de_Telefone_Movel_Celular.xlsx'

df = pd.read_excel(
    arquivo,
    sheet_name='Tab 1.3.1.1 a 1.3.1.3',
    header=None
)

regioes = [
    'Brasil',
    'Norte',
    'Nordeste',
    'Sudeste',
    'Sul',
    'Centro-Oeste'
]

# Tabela 1.3.1.1 - Quantidade de pessoas
tabela_quantidade = df.iloc[4:43, 0:7].copy()
tabela_quantidade.columns = ['Categoria'] + regioes

# Tabela 1.3.1.2 - Distribuição percentual
tabela_distribuicao = df.iloc[4:43, 7:14].copy()
tabela_distribuicao.columns = ['Categoria'] + regioes

# Tabela 1.3.1.3 - Percentual da população
tabela_percentual = df.iloc[4:43, 14:21].copy()
tabela_percentual.columns = ['Categoria'] + regioes

# Remover linhas vazias
tabela_quantidade = tabela_quantidade.dropna(subset=['Categoria'])
tabela_distribuicao = tabela_distribuicao.dropna(subset=['Categoria'])
tabela_percentual = tabela_percentual.dropna(subset=['Categoria'])

# Converter valores para numéricos
for tabela in [tabela_quantidade, tabela_distribuicao, tabela_percentual]:
    for coluna in regioes:
        tabela[coluna] = pd.to_numeric(
            tabela[coluna], errors='coerce'
        )

print('QUANTIDADE DE PESSOAS')
print(tabela_quantidade)

print('\nDISTRIBUIÇÃO PERCENTUAL')
print(tabela_distribuicao)

print('\nPERCENTUAL DA POPULAÇÃO')
print(tabela_percentual)

def organizar_categorias(tabela):

    tabela = tabela.copy()

    tabela['Categoria'] = tabela['Categoria'].astype(str).str.strip()

    sexo_atual = 'Total'
    sexos = []
    faixas_etarias = []

    for categoria in tabela['Categoria']:

        categoria_limpa = categoria.strip().lower()

        if categoria_limpa == 'homens':
            sexo_atual = 'Homens'
            sexo = 'Homens'
            faixa = 'Total'

        elif categoria_limpa == 'mulheres':
            sexo_atual = 'Mulheres'
            sexo = 'Mulheres'
            faixa = 'Total'

        elif categoria_limpa == 'total':
            sexo = 'Total'
            faixa = 'Total'
            sexo_atual = 'Total'

        else:
            sexo = sexo_atual
            faixa = categoria

        sexos.append(sexo)
        faixas_etarias.append(faixa)

    tabela['Sexo'] = sexos
    tabela['Faixa_Etaria'] = faixas_etarias

    return tabela

tabela_quantidade = organizar_categorias(tabela_quantidade)

tabela_distribuicao = organizar_categorias(tabela_distribuicao)

tabela_percentual = organizar_categorias(tabela_percentual)

renomear_colunas = {
    'Centro-Oeste': 'Centro_Oeste',
    'Faixa_Etaria': 'Faixa_Etaria'
}

for tabela in [tabela_quantidade, tabela_distribuicao, tabela_percentual]:

    tabela.rename(columns=renomear_colunas, inplace=True)

    tabela.drop(columns=['Categoria'], inplace=True)

    tabela.reset_index(drop=True, inplace=True)

def transformar_formato_longo(tabela, indicador, ano):

    df_long = tabela.melt(
        id_vars=['Sexo', 'Faixa_Etaria'],
        var_name='Regiao',
        value_name='Valor'
    )

    df_long['Indicador'] = indicador
    df_long['Ano'] = ano

    return df_long

ano = 2014

dados_quantidade = transformar_formato_longo(
    tabela_quantidade,
    'Quantidade de pessoas',
    ano
)

dados_distribuicao = transformar_formato_longo(
    tabela_distribuicao,
    'Distribuicao percentual',
    ano
)

dados_percentual = transformar_formato_longo(
    tabela_percentual,
    'Percentual da populacao com telefone',
    ano
)

dados_telefone = pd.concat(
    [
        dados_quantidade,
        dados_distribuicao,
        dados_percentual
    ],
    ignore_index=True
)

print(dados_telefone.head(20))

print('\nDimensões finais:', dados_telefone.shape)

print('\nColunas:', dados_telefone.columns.tolist())

dados_telefone.to_csv(
    'posse_telefone_2014.csv',
    index=False,
    encoding='utf-8-sig'
)

with pd.ExcelWriter(
    'posse_telefone_2014.xlsx',
    engine='openpyxl'
) as writer:

    tabela_quantidade.to_excel(
        writer,
        sheet_name='Quantidade',
        index=False
    )

    tabela_distribuicao.to_excel(
        writer,
        sheet_name='Distribuicao',
        index=False
    )

    tabela_percentual.to_excel(
        writer,
        sheet_name='Percentual',
        index=False
    )

print('Arquivo de posse de telefone exportado!')
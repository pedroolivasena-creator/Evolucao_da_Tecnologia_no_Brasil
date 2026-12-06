import pandas as pd
import percentual

# Ler arquivo XLS
df = pd.read_excel(
    "03celular.xls",
    engine="xlrd"
)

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

# Valores nulos
print('\nTotal de valores nulos:', df.isnull().sum().sum())

# Contar duplicadas antes da remoção
print('Duplicadas antes:', df.duplicated().sum())

# Remover linhas duplicadas
df = df.drop_duplicates()

# Contar duplicadas depois da remoção
print('Duplicadas depois:', df.duplicated().sum())

# Mostrar tabela tratada
print(df.to_string())

arquivo = '03celular.xls'

df = pd.read_excel(
    arquivo,
    sheet_name='Tab 1.3.1.1 a 1.3.1.3',
    header=None,
    engine='xlrd'
)

# Regiões
regioes = [
    'Brasil',
    'Norte',
    'Nordeste',
    'Sudeste',
    'Sul',
    'Centro-Oeste'
]

# Extrair a Tabela 1.3.1.3
tabela_percentual = df.iloc[4:44, 14:21].copy()

# Definir nomes das colunas
tabela_percentual.columns = ['Categoria'] + regioes

# Remover linhas sem categoria
tabela_percentual = tabela_percentual.dropna(
    subset=['Categoria']
)

# Converter valores para numérico
for regiao in regioes:
    tabela_percentual[regiao] = pd.to_numeric(
        tabela_percentual[regiao],
        errors='coerce'
    )

print(tabela_percentual.to_string(index=False))

def organizar_categorias(tabela):
    tabela = tabela.copy()

    sexo_atual = 'Total'
    sexos = []
    faixas = []

    for categoria in tabela['Categoria']:
        categoria = str(categoria).strip()

        if categoria == 'Homens':
            sexo_atual = 'Homens'
            sexo = 'Homens'
            faixa = 'Total'

        elif categoria == 'Mulheres':
            sexo_atual = 'Mulheres'
            sexo = 'Mulheres'
            faixa = 'Total'

        elif categoria == 'Total':
            sexo_atual = 'Total'
            sexo = 'Total'
            faixa = 'Total'

        else:
            sexo = sexo_atual
            faixa = categoria

        sexos.append(sexo)
        faixas.append(faixa)

    tabela['Sexo'] = sexos
    tabela['Faixa_Etaria'] = faixas

    return tabela


tabela_percentual = organizar_categorias(tabela_percentual)

print(tabela_percentual.to_string(index=False))

def organizar_categorias(tabela):
    tabela = tabela.copy()

    sexo_atual = 'Total'
    sexos = []
    faixas = []

    for categoria in tabela['Categoria']:
        categoria = str(categoria).strip()

        if categoria == 'Homens':
            sexo_atual = 'Homens'
            sexo = 'Homens'
            faixa = 'Total'

        elif categoria == 'Mulheres':
            sexo_atual = 'Mulheres'
            sexo = 'Mulheres'
            faixa = 'Total'

        elif categoria == 'Total':
            sexo_atual = 'Total'
            sexo = 'Total'
            faixa = 'Total'

        else:
            sexo = sexo_atual
            faixa = categoria

        sexos.append(sexo)
        faixas.append(faixa)

    tabela['Sexo'] = sexos
    tabela['Faixa_Etaria'] = faixas

    return tabela


tabela_percentual = organizar_categorias(tabela_percentual)

print(tabela_percentual.to_string(index=False))

dados_celular = tabela_percentual.melt(
    id_vars=['Sexo', 'Faixa_Etaria'],
    var_name='Regiao',
    value_name='Percentual'
)

dados_celular['Ano'] = 2013

print(dados_celular.head(15))
print('\nDimensões:', dados_celular.shape)

# Verificar valores nulos
print('Valores nulos:')
print(dados_celular.isnull().sum())

# Verificar duplicatas
print('\nRegistros duplicados:')
print(dados_celular.duplicated().sum())

# Verificar regiões
print('\nRegiões:')
print(dados_celular['Regiao'].unique())

# Verificar categorias de sexo
print('\nSexo:')
print(dados_celular['Sexo'].unique())

# Verificar faixas etárias
print('\nFaixas etárias:')
print(dados_celular['Faixa_Etaria'].unique())

# Estatísticas descritivas
print('\nEstatísticas:')
print(dados_celular['Percentual'].describe())

# Extrair a Tabela 1.3.1.1
tabela_quantidade = df.iloc[4:44, 0:7].copy()

# Definir nomes das colunas
tabela_quantidade.columns = ['Categoria'] + regioes

# Remover linhas sem categoria
tabela_quantidade = tabela_quantidade.dropna(
    subset=['Categoria']
)

# Converter valores para numérico
for regiao in regioes:
    tabela_quantidade[regiao] = pd.to_numeric(
        tabela_quantidade[regiao],
        errors='coerce'
    )

print(tabela_quantidade.to_string(index=False))

tabela_quantidade = organizar_categorias(tabela_quantidade)

print(tabela_quantidade.to_string(index=False))

tabela_quantidade = tabela_quantidade.drop(
    columns=['Categoria']
)

tabela_quantidade = tabela_quantidade.rename(
    columns={'Centro-Oeste': 'Centro_Oeste'}
)

dados_quantidade = tabela_quantidade.melt(
    id_vars=['Sexo', 'Faixa_Etaria'],
    var_name='Regiao',
    value_name='Quantidade'
)

dados_quantidade['Indicador'] = 'Quantidade de pessoas'
dados_quantidade['Ano'] = 2013

print(dados_quantidade.head(15))

# Extrair a Tabela 1.3.1.2
tabela_distribuicao = df.iloc[4:44, 7:14].copy()

# Definir nomes das colunas
tabela_distribuicao.columns = ['Categoria'] + regioes

# Remover linhas sem categoria
tabela_distribuicao = tabela_distribuicao.dropna(
    subset=['Categoria']
)

# Converter valores para numérico
for regiao in regioes:
    tabela_distribuicao[regiao] = pd.to_numeric(
        tabela_distribuicao[regiao],
        errors='coerce'
    )

print(tabela_distribuicao.to_string(index=False))

tabela_distribuicao = organizar_categorias(
    tabela_distribuicao
)

tabela_distribuicao = tabela_distribuicao.drop(
    columns=['Categoria']
)

tabela_distribuicao = tabela_distribuicao.rename(
    columns={'Centro-Oeste': 'Centro_Oeste'}
)

dados_distribuicao = tabela_distribuicao.melt(
    id_vars=['Sexo', 'Faixa_Etaria'],
    var_name='Regiao',
    value_name='Distribuicao_Percentual'
)

dados_distribuicao['Indicador'] = 'Distribuicao percentual'
dados_distribuicao['Ano'] = 2013

print(dados_distribuicao.head(15))

print('\nDimensões:', dados_distribuicao.shape)

dados_distribuicao = tabela_distribuicao.melt(
    id_vars=['Sexo', 'Faixa_Etaria'],
    var_name='Regiao',
    value_name='Distribuicao_Percentual'
)

dados_distribuicao['Indicador'] = 'Distribuicao percentual'
dados_distribuicao['Ano'] = 2013

print(dados_distribuicao.head(15))

print('\nDimensões:', dados_distribuicao.shape)

print('Valores nulos:')
print(dados_distribuicao.isnull().sum())

print('\nDuplicatas:')
print(dados_distribuicao.duplicated().sum())

print('\nEstatísticas da distribuição:')
print(
    dados_distribuicao[
        'Distribuicao_Percentual'
    ].describe()
)

# Quantidade de pessoas
base_quantidade = dados_quantidade[
    ['Sexo', 'Faixa_Etaria', 'Regiao', 'Quantidade', 'Ano']
].copy()

# Distribuição percentual
base_distribuicao = dados_distribuicao[
    ['Sexo', 'Faixa_Etaria', 'Regiao',
     'Distribuicao_Percentual', 'Ano']
].copy()

# Percentual da população com celular
base_percentual = dados_celular[
    ['Sexo', 'Faixa_Etaria', 'Regiao', 'Percentual', 'Ano']
].copy()

chaves = ['Sexo', 'Faixa_Etaria', 'Regiao', 'Ano']

dados_completos = base_quantidade.merge(
    base_distribuicao,
    on=chaves,
    how='inner',
    validate='one_to_one'
)

dados_completos = dados_completos.merge(
    base_percentual,
    on=chaves,
    how='inner',
    validate='one_to_one'
)

dados_completos = dados_completos[
    [
        'Ano',
        'Regiao',
        'Sexo',
        'Faixa_Etaria',
        'Quantidade',
        'Distribuicao_Percentual',
        'Percentual'
    ]
]

print(dados_completos.head(20))

print('\nDimensões:')
print(dados_completos.shape)

print('\nValores nulos:')
print(dados_completos.isnull().sum())

print('\nDuplicatas:')
print(dados_completos.duplicated().sum())

print('\nTipos de dados:')
print(dados_completos.dtypes)

print('REGIÕES POR DATAFRAME')

print('\nQuantidade:')
print(dados_quantidade['Regiao'].unique())

print('\nDistribuição:')
print(dados_distribuicao['Regiao'].unique())

print('\nPercentual:')
print(dados_celular['Regiao'].unique())


print('\nDIMENSÕES DOS DATAFRAMES')

print('Quantidade:', dados_quantidade.shape)
print('Distribuição:', dados_distribuicao.shape)
print('Percentual:', dados_celular.shape)

print(dados_celular['Percentual'].head(15))

print('\nTipo da coluna:')
print(dados_celular['Percentual'].dtype)

chaves = ['Sexo', 'Faixa_Etaria', 'Regiao', 'Ano']

comparacao = (
    dados_quantidade[chaves]
    .merge(
        dados_distribuicao[chaves],
        on=chaves,
        how='outer',
        indicator='comparacao'
    )
)

print(comparacao['comparacao'].value_counts())

print('REGIÕES POR DATAFRAME')

print('\nQuantidade:')
print(dados_quantidade['Regiao'].unique())

print('\nDistribuição:')
print(dados_distribuicao['Regiao'].unique())

print('\nPercentual:')
print(dados_celular['Regiao'].unique())


print('\nDIMENSÕES DOS DATAFRAMES')

print('Quantidade:', dados_quantidade.shape)
print('Distribuição:', dados_distribuicao.shape)
print('Percentual:', dados_celular.shape)

print(dados_celular['Percentual'].head(15))

print('\nTipo da coluna:')
print(dados_celular['Percentual'].dtype)

chaves = ['Sexo', 'Faixa_Etaria', 'Regiao', 'Ano']

comparacao = (
    dados_quantidade[chaves]
    .merge(
        dados_distribuicao[chaves],
        on=chaves,
        how='outer',
        indicator='comparacao'
    )
)

print('\n========== QUANTIDADE ==========')
print(dados_quantidade.columns.tolist())
print(dados_quantidade.head(10).to_string())

print('\n========== DISTRIBUIÇÃO ==========')
print(dados_distribuicao.columns.tolist())
print(dados_distribuicao.head(10).to_string())

print('\n========== PERCENTUAL ==========')
print(dados_celular.columns.tolist())
print(dados_celular.head(10).to_string())

print('\n========== TIPOS DE DADOS ==========')
print(dados_celular.dtypes)

print('\nVALORES DE REGIAO:')
print(dados_celular['Regiao'].value_counts(dropna=False))

print('\nVALORES DE PERCENTUAL:')
print(dados_celular['Percentual'].value_counts(dropna=False).head(30))

print('\nREGISTROS COM CATEGORIA:')
print(
    dados_celular[
        dados_celular['Regiao'] == 'Categoria'
    ].head(20).to_string()
)

print(
    dados_celular.groupby('Ano').size()
)

print(
    dados_celular.groupby(['Ano', 'Regiao']).size()
)

percentuais_numericos = pd.to_numeric(
    dados_celular['Percentual'],
    errors='coerce'
)

print('Valores não numéricos:')
print(
    dados_celular[percentuais_numericos.isna()]
    .to_string()
)

print(
    dados_celular[
        dados_celular['Regiao'] == 'Brasil'
    ].head(15).to_string(index=False)
)

print('\nÚLTIMOS REGISTROS:')
print(dados_celular.tail(15).to_string(index=False))

print('\nREGISTROS NUMÉRICOS:')

print(
    dados_celular[
        dados_celular['Regiao'] == 'Brasil'
    ]['Percentual'].head(15)
)

# Remover registros que não representam regiões
dados_celular = dados_celular[
    dados_celular['Regiao'] != 'Categoria'
].copy()

# Converter percentual para numérico
dados_celular['Percentual'] = pd.to_numeric(
    dados_celular['Percentual'],
    errors='coerce'
)

# Reiniciar índice
dados_celular = dados_celular.reset_index(drop=True)

print('DIMENSÕES APÓS CORREÇÃO:')
print(dados_celular.shape)

print('\nREGIÕES:')
print(dados_celular['Regiao'].unique())

print('\nTIPOS DE DADOS:')
print(dados_celular.dtypes)

chaves = ['Sexo', 'Faixa_Etaria', 'Regiao', 'Ano']

with pd.ExcelWriter(
    'dados_celular_2013.xlsx',
    engine='openpyxl'
) as writer:

    dados_quantidade.to_excel(
        writer,
        sheet_name='Quantidade',
        index=False
    )

    dados_distribuicao.to_excel(
        writer,
        sheet_name='Distribuicao',
        index=False
    )

    dados_celular.to_excel(
        writer,
        sheet_name='Percentual',
        index=False
    )

print('Arquivo Excel criado com sucesso!')
# Importação das bibliotecas
import pandas as pd
import glob
import os
from tqdm import tqdm  # Para barra de progresso
import numpy as np
import warnings
warnings.filterwarnings('ignore')


# caminho da pasta onde estão os arquivos
pasta = r"C:\Users\hugob\Downloads\Notas"

# lista todos os arquivos .xlsx da pasta
arquivos = glob.glob(os.path.join(pasta, "*.xlsx"))

# lista para armazenar os dataframes
dfs = []

for arquivo in tqdm(arquivos, desc="Processando arquivos"):
    # lê cada arquivo, pulando as 2 primeiras linhas
    df_unico = pd.read_excel(arquivo, skiprows=2)
    dfs.append(df_unico)

# concatena todos em um único dataframe
df = pd.concat(dfs, ignore_index=True)


# Excluir colunas que não são de interesse
df = df.drop(columns=['ID DIREC',
                      'ID MUNICÍPIO',
                      'ID ESCOLA',
                      'ID ETAPA ENSINO',
                      'PERIODICIDADE ETAPA ENSINO',
                      'ID SÉRIE',
                      'ID TURMA',
                      'TURMA',
                      'TURNO',
                      'ID PESSOA (PROFESSOR)',
                      'MATRICULA (PROFESSOR)',
                      'VÍNCULO',
                      'NOME DO PROFESSOR',
                      'DATA INÍCIO ALOCAÇÃO',
                      'DATA FIM ALOCAÇÃO',
                      'ID COMPONENTE CURRICULAR',
                      'PERIODICIDADE COMPONENTE CURRICULAR',
                      'ID PESSOA',
                      'RESULTADO FINAL',
                      'APROVEITAMENTO DE ESTUDO',
                      "NOTA 1º BIMESTRE",
                      "NOTA 2º BIMESTRE",
                      "NOTA 3º BIMESTRE",
                      "NOTA 4º BIMESTRE",
                      "MÉDIA ANUAL",
                      "EXAME FINAL",
                      "AVALIAÇÃO ESPECIAL",
                      "MÉDIA FINAL",
                      'COMPONENTE CURRICULAR'])


# Manter só Anos Finais e Ensino Médio:
valores_desejados = ['1ª SÉRIE',
                    '2ª SÉRIE',
                    '3ª SÉRIE',
                    '6º Ano',
                    '7º Ano',
                    '8º Ano',
                    '9º Ano',
                    '6º ANO',
                    '7º ANO',
                    '8º ANO',
                    '9º ANO']

df_EF_EM = df[df['SÉRIE'].isin(valores_desejados)]

# substituição das séries e manter padronização
mapeamento = {
    '6º Ano': '6º ANO',
    '7º Ano': '7º ANO',
    '8º Ano': '8º ANO',
    '9º Ano': '9º ANO'
}

df_EF_EM['SÉRIE'] = df_EF_EM['SÉRIE'].replace(mapeamento)

# Criar coluna de "ETAPA_RESUMIDA" para indicar Anos Finais ou Ensino Médio, de acordo com a série
# (São 46 etapas de ensino na base já filtrada pelas séries dos Anos Finais e Ensino Médio e pelos componentes da BNCC)
mapeamento_etapa = {
    '1ª SÉRIE': 'Ensino Médio',
    '2ª SÉRIE': 'Ensino Médio',
    '3ª SÉRIE': 'Ensino Médio',
    '6º ANO': 'Ens. Fund. - Anos Finais',
    '7º ANO': 'Ens. Fund. - Anos Finais',
    '8º ANO': 'Ens. Fund. - Anos Finais',
    '9º ANO': 'Ens. Fund. - Anos Finais'
}

df_EF_EM['ETAPA_RESUMIDA'] = df_EF_EM['SÉRIE'].map(mapeamento_etapa)


# Excluir duplicatas
df_EF_EM = df_EF_EM.drop_duplicates()


# Salvar o dataframe final em um novo arquivo Excel
df_EF_EM.to_excel('relatorio_geral_11-12-2025.xlsx', index=False)





#Importar as bibliotecas
import pandas as pd
import plotly.express as px
import streamlit as st



st.set_page_config(
    page_title='Dashboard Vacinação COVID-19',
    layout='wide'
)



# Criar a variável df e carregar o arquivo CSV

df = pd.read_csv('vacinacao.csv')



#dar um título para o dashboard
st.title('DASHVACINAÇÃO: Dados de Vacinação COVID-19 - 2021')



df[['date',
    'total_vaccinations',
    'people_fully_vaccinated',
    'daily_vaccinations']].info()

#Ver algumas linhas:
print(
    df[['date',
        'total_vaccinations',
        'people_fully_vaccinated',
        'daily_vaccinations']].head()
)

#Verificar se existem valores nulos:
print(
    df[['date',
        'total_vaccinations',
        'people_fully_vaccinated',
        'daily_vaccinations']]
    .isna()
    .sum()
)

df['date'] = pd.to_datetime(df['date'])

df['total_vaccinations'] = pd.to_numeric(
    df['total_vaccinations'],
    errors='coerce'
)

df['people_fully_vaccinated'] = pd.to_numeric(
    df['people_fully_vaccinated'],
    errors='coerce'
)

df['daily_vaccinations'] = pd.to_numeric(
    df['daily_vaccinations'],
    errors='coerce'
)


df['location'].unique()

for pais in df['location'].unique():
    print(pais)

df['location'] = df['location'].str.strip()
df['location'] = df['location'].str.upper()
df['location'] = df['location'].str.replace(
    'BRAZIL',
    'BRASIL'
)

df.info()

#corrigir a data
df['date'] = pd.to_datetime(df['date'])

df['date'].dtype

#Corrigir os campos numéricos
df['total_vaccinations'] = pd.to_numeric(
    df['total_vaccinations'],
    errors='coerce'
)

df['people_fully_vaccinated'] = pd.to_numeric(
    df['people_fully_vaccinated'],
    errors='coerce'
)

df['daily_vaccinations'] = pd.to_numeric(
    df['daily_vaccinations'],
    errors='coerce'
)

#Verificar os países
df['location'] = df['location'].str.strip()

df['location'] = df['location'].str.upper()

df['location'] = df['location'].str.replace(
    'BRAZIL',
    'BRASIL'
)

df.info()

print(df['location'].unique())

df[
    ['total_vaccinations',
     'people_fully_vaccinated',
     'daily_vaccinations']
].dtypes

for pais in df['location'].unique():
    print(pais)


fig1 = px.line(
    df,
    x='date',
    y='total_vaccinations',
    color='location',
    title='Total de Vacinações por Data e País'
)

fig1.update_layout(
    xaxis_title='Data',
    yaxis_title='Total de Vacinações',
    title_font_size=24
)
#fig1.show()
st.plotly_chart(fig1, use_container_width=True)



df_pizza = df.query(
    'location == "BRASIL" or location == "INDIA" or location == "UNITED STATES"'
)

df_pizza = (
    df_pizza.groupby('location')['people_fully_vaccinated']
            .max()
            .reset_index()
)

fig2 = px.pie(
    df_pizza,
    values='people_fully_vaccinated',
    names='location',
    title='Pessoas Totalmente Vacinadas'
)

fig2.update_traces(textinfo='label+percent+value')

#fig2.show()

st.plotly_chart(fig2, use_container_width=True)



df_hist = df.query(
    'location == "ASIA" or location == "CHINA"'
)

fig3 = px.histogram(
    df_hist,
    x='location',
    y='daily_vaccinations',
    color='location',
    title='Vacinações Diárias na Ásia e na China'
)

fig3.update_layout(
    xaxis_title='Local',
    yaxis_title='Vacinações Diárias'
)
#fig3.show()
st.plotly_chart(fig3, use_container_width=True)

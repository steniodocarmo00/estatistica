import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Dashboard de Saúde do Sono",
    layout="wide"
)

df = pd.read_csv('dashboard.csv')

st.sidebar.header("Filtros")

ocupacao = st.sidebar.multiselect(
    "Selecione a Ocupação:",
    options=df['Occupation'].unique(),
    default=df['Occupation'].unique()
)

genero = st.sidebar.multiselect(
    "Selecione o Gênero:",
    options=df['Gender'].unique(),
    default=df['Gender'].unique()
)

imc = st.sidebar.multiselect(
    "Selecione a Categoria de IMC:",
    options=df['BMI Category'].unique(),
    default=df['BMI Category'].unique()
)

disturbio_sono = st.sidebar.multiselect(
    "Selecione o Distúrbio do Sono:",
    options=df['Sleep Disorder'].unique(),
    default=df['Sleep Disorder'].unique()
)

selecao_df = df.query(
    "Occupation == @ocupacao & Gender == @genero & `BMI Category` == @imc & `Sleep Disorder` == @disturbio_sono"
)

if selecao_df.empty:
    st.warning("Nenhum dado encontrado")
    st.stop()

st.title("Dashboard de Saúde do Sono")
st.markdown("##")

participantes_totais = len(selecao_df)
media_duracao_sono = round(selecao_df['Sleep Duration'].mean(), 1)
moda_qualidade_sono = selecao_df['Quality of Sleep'].mode()[0]
moda_estresse = selecao_df['Stress Level'].mode()[0]

coluna_esquerda, coluna_meio, coluna_direita, coluna_ultima = st.columns(4)
with coluna_esquerda:
    st.subheader("Participantes:")
    st.subheader(f"{participantes_totais}")
with coluna_meio:
    st.subheader("Duração Média do Sono:")
    st.subheader(f"{media_duracao_sono} horas")
with coluna_direita:
    st.subheader("Qualidade de Sono Frequente:")
    st.subheader(f"{moda_qualidade_sono}")
with coluna_ultima:
    st.subheader("Nível de Estresse Frequente:")
    st.subheader(f"{moda_estresse}")

st.markdown("---")

scatter_estresse_qualidade_sono = px.scatter(
    selecao_df,
    x="Quality of Sleep",
    y="Sleep Duration",
    color="Stress Level",
    size="Sleep Duration",
    hover_name="Occupation",
    title="<b>Relação entre Duração, Qualidade e Nível de Estresse do Sono</b>",
    category_orders={"Quality of Sleep": ["Very Bad", "Bad", "Moderate", "Good", "Very Good", "Excellent"]},
    color_discrete_sequence=px.colors.qualitative.Plotly
)
scatter_estresse_qualidade_sono.update_layout(legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))

df_agrupado = selecao_df.groupby('Occupation')['Sleep Duration'].mean().sort_values(ascending=True)
barra_duracao_sono_ocupacao = px.bar(
    df_agrupado,
    x=df_agrupado.values,
    y=df_agrupado.index,
    orientation='h',
    title="<b>Média de Duração do Sono por Ocupação</b>",
    labels={'x': 'Duração Média do Sono (horas)', 'y': 'Ocupação'}
)
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(barra_duracao_sono_ocupacao, use_container_width=True)

with col2:
    qualidade_qtd = selecao_df['Quality of Sleep'].value_counts()
    qualidade_pizza = px.pie(
        values=qualidade_qtd.values,
        names=qualidade_qtd.index,
        title="<b>Distribuição da Qualidade do Sono</b>"
    )
    st.plotly_chart(qualidade_pizza, use_container_width=True)

st.plotly_chart(scatter_estresse_qualidade_sono, use_container_width=True)


st.markdown("### Dados Detalhados")
st.dataframe(selecao_df)    
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Finanças", page_icon=":money_with_wings:", layout="wide")

st.markdown("""
            # Boas Vindas
            
            ## Nosso APP Financeiros!
            
            Espero que você curta a experiencia da  nossa solução para organização financeira
             """)

# Widget de upload de dados
uploaded_file = st.file_uploader("Faça o upload do seu dados aqui", type=["csv"])

# Verificar se algum arquivo foi feito upload
if uploaded_file:

    # Ler o arquivo CSV usando pandas
    df = pd.read_csv(uploaded_file)
    df["Data"] = pd.to_datetime(df["Data"], format="%d/%m/%Y").dt.date  # Converter a coluna "Data" para datetime, ignorando erros

    # Exibir os dados em uma tabela
    exp1 = st.expander("Dados Brutos")
    columns_fmt = {"Valor": st.column_config.NumberColumn("Valor", format="R$ %f")}
    exp1.dataframe(df, hide_index=True, column_config=columns_fmt)

    # Visão Institucional
    exp2 = st.expander("Instituições")
    df_instituicao = df.pivot_table(index="Data", columns="Instituição", values="Valor")
    
    tab_data, tab_history, tab_share = exp2.tabs(["Dados", "Histórico", "Distribuição"])

    with tab_data:
        st.dataframe(df_instituicao)

    with tab_history:
        st.line_chart(df_instituicao)
    
    with tab_share:

        date = st.selectbox("Filtro Data", options=df_instituicao.index)
        
        #Obtenha a ultima data de dados
        st.bar_chart(df_instituicao.loc[date])


# Não tem arquivo..
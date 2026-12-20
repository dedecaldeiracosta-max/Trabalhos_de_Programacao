import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ECONOMICS DASHBOARD
# Painel de Visualização de Dados Económicos
# Banco de Portugal - BPstat

# Configurar a página
st.set_page_config(
    page_title="Economics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Título
st.title("Economics Dashboard")
st.subheader("Painel de Visualização de Dados Económicos")
st.write("Banco de Portugal - BPstat")

st.divider()

# 1. CARREGAMENTO DOS DADOS
st.header("1. Carregamento dos dados económicos")

ficheiro = st.file_uploader(
    "Seleciona um ficheiro CSV do Banco de Portugal",
    type=["csv"]
)

if ficheiro is not None:

    try:
        # Ler o ficheiro CSV
        dados = pd.read_csv(
            ficheiro,
            sep=";",
            encoding="latin-1"
        )

        # Verificar se o CSV foi separado corretamente
        if len(dados.columns) == 1:
            ficheiro.seek(0)
            dados = pd.read_csv(
                ficheiro,
                sep=None,
                engine="python",
                encoding="latin-1"
            )

        # Limpar nomes das colunas
        dados.columns = dados.columns.str.strip()

        # Converter valores para números
        dados["Valor"] = pd.to_numeric(
            dados["Valor"].astype(str).str.replace(",", ".", regex=False),
            errors="coerce"
        )

        # Converter datas
        dados["Período de referência"] = pd.to_datetime(
            dados["Período de referência"],
            errors="coerce"
        )

        st.success("Ficheiro carregado com sucesso!")

        # Mostrar os dados
        st.subheader("Dados económicos")
        st.dataframe(dados)

        st.write("Número de linhas:", len(dados))
        st.write("Número de colunas:", len(dados.columns))

        st.divider()

        # 2. ANÁLISE DOS DADOS
        st.header("2. Análise dos dados económicos")

        # Escolher a série económica
        variaveis = dados["Designação da série (PT)"].dropna().unique()

        variavel = st.selectbox(
            "Escolhe a variável económica:",
            variaveis
        )

        # Filtrar os dados escolhidos
        dados_grafico = dados[
            dados["Designação da série (PT)"] == variavel
        ].copy()

        # Remover valores vazios
        dados_grafico = dados_grafico.dropna(
            subset=["Valor", "Período de referência"]
        )

        # Ordenar por data
        dados_grafico = dados_grafico.sort_values(
            "Período de referência"
        )

        # Estatísticas descritivas
        st.subheader("Estatísticas descritivas")

        st.write(dados_grafico["Valor"].describe())

        st.divider()

        # 3. VISUALIZAÇÃO GRÁFICA
        st.header("3. Visualização gráfica")

        fig, ax = plt.subplots(figsize=(12, 5))

        ax.plot(
            dados_grafico["Período de referência"],
            dados_grafico["Valor"],
            marker="o",
            linewidth=2
        )

        ax.set_title("Evolução de " + variavel)
        ax.set_xlabel("Período de referência")
        ax.set_ylabel("Valor")
        ax.grid(True)

        plt.xticks(rotation=45)
        plt.tight_layout()

        st.pyplot(fig)

        plt.close(fig)

        st.divider()

        # 4. EXPORTAÇÃO DOS RESULTADOS
        st.header("4. Exportação dos resultados")

        csv = dados_grafico.to_csv(
            index=False,
            sep=";"
        ).encode("utf-8")

        st.download_button(
            label="Descarregar dados analisados",
            data=csv,
            file_name="dados_economicos.csv",
            mime="text/csv"
        )

    except Exception as erro:
        st.error("Ocorreu um erro:")
        st.error(str(erro))

else:
    st.info("Ainda não foi selecionado nenhum ficheiro.")

# FIM DO PROGRAMA


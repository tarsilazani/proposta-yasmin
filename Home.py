import streamlit as st

st.set_page_config(
    page_title="Plano de Estudos – Python para Dados",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== TÍTULO =====
st.title("📊 Plano de Estudos – Python para Análise e Visualização de Dados")
st.subheader("Aulas particulares | Foco prático", divider="grey")

# ===== APRESENTAÇÃO =====
st.markdown("""
### 🎯 Objetivo do curso
Capacitar o aluno a **tratar, analisar e visualizar dados em Python**, 
utilizando bibliotecas amplamente adotadas no mercado, 
finalizando com a construção de **dashboards interativos em Streamlit**.
""")

# ===== INFORMAÇÕES GERAIS =====
col1, col2 = st.columns(2)

with col1:
    st.metric("⏱️ Duração", "8 aulas", "1h cada")

with col2:
    st.metric("📦 Projeto Final", "Dashboard interativo")

st.metric("🛠️ Ferramentas", "Pandas | Matplotlib | Altair | Streamlit")

st.subheader("", divider="grey")

# ===== MÓDULOS =====
st.markdown("## 🧩 Estrutura do Curso")

with st.expander("🔹 Módulo 1 – Fundamentos e Pandas"):
    st.markdown("""
    **Aula 1 – Introdução ao Python**
    - Tipos de dados  
    - Entrada e saída de dados  
    - Estruturas de controle (if, loops)

    **Aula 2 – Pandas Básico**
    - DataFrames e Series  
    - Leitura de arquivos (CSV / Excel)  
    - Inspeção de dados

    **Aula 3 – Tratamento de Dados**
    - Limpeza de dados  
    - Filtros e seleções  
    - Transformações de colunas
    """)

with st.expander("🔹 Módulo 2 – Visualização de Dados"):
    st.markdown("""
    **Aula 4 – Matplotlib**
    - Gráficos de linha, barra e pizza  
    - Customização de gráficos

    **Aula 5 – Altair**  
    - Gráficos interativos
    - Boas práticas na apresentação de informações  
    """)

with st.expander("🔹 Módulo 3 – Streamlit e Projeto Final"):
    st.markdown("""
    **Aula 6 – Introdução ao Streamlit**
    - Estrutura de uma aplicação  
    - Widgets básicos

    **Aula 7 – Integração de Dados e Gráficos**
    - Exibição de tabelas  
    - Gráficos dinâmicos

    **Aula 8 – Projeto Final**
    - Criação de um dashboard completo  
    - Filtros e visualizações interativas
    - Deploy de um dashboard público
    """)

# ===== ENCERRAMENTO =====
st.subheader("", divider="grey")
col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    ### ✅ Resultado esperado
    Ao final do curso, o aluno será capaz de:
    - Tratar dados com Pandas  
    - Criar visualizações claras e interativas  
    - Desenvolver aplicações em Streamlit  
    """)
with col2:
    st.markdown("""
### 💰 Investimento:
- O investimento no curso é de **R$ 85,00 por hora/aula**, sendo recomendada uma aula por semana.  
- O valor engloba o encontro síncrono, a elaboração de exercícios personalizados, disponibilizados ao final de cada aula, e a correção desses exercícios entre os encontros.  
""")


st.title("Exemplos:")
st.markdown("""
    As páginas que acompanham o Home são exemplos de projetos pessoais desenvolvidos com as ferramentas trabalhadas no curso. A partir dele, é possível a visualização clara das habilidades a serem nutridas e lapidadas durante as aulas.
""")


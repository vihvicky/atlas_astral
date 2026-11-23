import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup
import os

# Configuração inicial da página
st.set_page_config(page_title="Atlas Astral", page_icon="☀️", layout="wide")

# Paleta de cores por elemento (reaproveitada do trabalho inicial)
CORES_SIGNOS = {
    "Áries": "#ef4444", "Leão": "#ef4444", "Sagitário": "#ef4444",       # Fogo
    "Touro": "#22c55e", "Virgem": "#22c55e", "Capricórnio": "#22c55e",  # Terra
    "Câncer": "#3b82f6", "Escorpião": "#3b82f6", "Peixes": "#3b82f6",    # Água
    "Gêmeos": "#c084fc", "Libra": "#c084fc", "Aquário": "#c084fc"       # Ar
}

CONTINENTES_PADRAO = ["América", "Europa", "Ásia", "África", "Oceania"]
SETORES_PADRAO = [
    "Cientistas e Inventores",
    "Líderes e Pensadores Sociais",
    "Atores",
    "Cantores",
    "Jogadores de Futebol",
    "Jogadores de Vôlei",
    "Influencers",
    "Ginastas"
]

# ==============================================================================
# ESTILO VISUAL: FUNDO ROXO ESTRELADO + DETALHES DOURADOS
# ==============================================================================
st.markdown("""
<style>
    .stApp {
        background-color: #170d26;
        background-image:
            radial-gradient(circle at 20% 20%, rgba(192, 132, 252, 0.20) 0%, transparent 45%),
            radial-gradient(circle at 80% 75%, rgba(250, 204, 21, 0.14) 0%, transparent 50%),
            radial-gradient(#e9d5ff 1px, transparent 1px);
        background-size: 100% 100%, 100% 100%, 45px 45px;
        color: #f3e8ff;
    }
    h1, h2, h3 {
        color: #fde047 !important;
        text-shadow: 0 0 14px rgba(250, 204, 21, 0.35);
    }
    .stButton > button {
        background-color: rgba(88, 44, 138, 0.85);
        color: #fef08a;
        border: 1.5px solid #facc15;
        border-radius: 25px;
        padding: 0.55rem 1.6rem;
        font-weight: 600;
        transition: 0.3s;
    }
    .stButton > button:hover {
        background-color: #7e22ce;
        border-color: #fef08a;
        color: #ffffff;
    }
    div[data-testid="stMetric"] {
        background: rgba(46, 20, 77, 0.78);
        border: 1px solid rgba(250, 204, 21, 0.45);
        padding: 14px;
        border-radius: 15px;
    }
</style>
""", unsafe_allow_html=True)


# ==============================================================================
# 1. CLASSE PERSONALIDADE (Cálculo automático de signo e tempo até a fama)
# ==============================================================================
class Personalidade:
    def __init__(self, nome, data_nasc, ano_fama, continente, setor):
        self.nome = nome.strip()
        self.data_nasc = data_nasc.strip()
        self.ano_fama = int(ano_fama)
        self.continente = continente.strip()
        self.setor = setor.strip()

        dia, mes, ano_nasc = map(int, self.data_nasc.split("/"))
        self.ano_nasc = ano_nasc
        self.signo = self.calcular_signo(dia, mes)
        self.tempo_fama = self.ano_fama - self.ano_nasc

        if self.tempo_fama < 0:
            raise ValueError("Ano de fama menor que o ano de nascimento.")

    @staticmethod
    def calcular_signo(dia, mes):
        if (mes == 3 and dia >= 21) or (mes == 4 and dia <= 19):
            return "Áries"
        elif (mes == 4 and dia >= 20) or (mes == 5 and dia <= 20):
            return "Touro"
        elif (mes == 5 and dia >= 21) or (mes == 6 and dia <= 20):
            return "Gêmeos"
        elif (mes == 6 and dia >= 21) or (mes == 7 and dia <= 22):
            return "Câncer"
        elif (mes == 7 and dia >= 23) or (mes == 8 and dia <= 22):
            return "Leão"
        elif (mes == 8 and dia >= 23) or (mes == 9 and dia <= 22):
            return "Virgem"
        elif (mes == 9 and dia >= 23) or (mes == 10 and dia <= 22):
            return "Libra"
        elif (mes == 10 and dia >= 23) or (mes == 11 and dia <= 21):
            return "Escorpião"
        elif (mes == 11 and dia >= 22) or (mes == 12 and dia <= 21):
            return "Sagitário"
        elif (mes == 12 and dia >= 22) or (mes == 1 and dia <= 19):
            return "Capricórnio"
        elif (mes == 1 and dia >= 20) or (mes == 2 and dia <= 18):
            return "Aquário"
        else:
            return "Peixes"

    def para_dicionario(self):
        return {
            "Nome": self.nome,
            "Nascimento": self.data_nasc,
            "Ano Fama": self.ano_fama,
            "Tempo até Fama (anos)": self.tempo_fama,
            "Continente": self.continente,
            "Setor": self.setor,
            "Signo": self.signo
        }


# ==============================================================================
# 2. CLASSE LEITORA DE HTML (BeautifulSoup)
# ==============================================================================
class LeitorHTML:
    def __init__(self, caminho="continentes.html"):
        self.caminho = caminho

    def carregar_dataframe(self):
        pessoas = []
        nomes_vistos = set()

        if os.path.exists(self.caminho):
            with open(self.caminho, "r", encoding="utf-8") as arq:
                soup = BeautifulSoup(arq.read(), "html.parser")
                for linha in soup.select("table#tabela-dados tbody tr"):
                    cols = [td.get_text(strip=True) for td in linha.find_all("td")]
                    if len(cols) == 5:
                        try:
                            p = Personalidade(cols[0], cols[1], cols[2], cols[3], cols[4])
                            if p.nome.lower() not in nomes_vistos:
                                nomes_vistos.add(p.nome.lower())
                                pessoas.append(p.para_dicionario())
                        except Exception:
                            continue

        return pd.DataFrame(pessoas)

    def adicionar_registro(self, nome, data_nasc, ano_fama, continente, setor):
        nova_pessoa = Personalidade(nome, data_nasc, ano_fama, continente, setor)

        with open(self.caminho, "r", encoding="utf-8") as arq:
            soup = BeautifulSoup(arq.read(), "html.parser")

        tbody = soup.select_one("table#tabela-dados tbody")
        nova_tr = soup.new_tag("tr")
        for valor in [nova_pessoa.nome, nova_pessoa.data_nasc, str(nova_pessoa.ano_fama), nova_pessoa.continente, nova_pessoa.setor]:
            td = soup.new_tag("td")
            td.string = valor
            nova_tr.append(td)

        tbody.append(nova_tr)
        with open(self.caminho, "w", encoding="utf-8") as arq:
            arq.write(str(soup.prettify()))

    def remover_registro(self, nome_alvo):
        with open(self.caminho, "r", encoding="utf-8") as arq:
            soup = BeautifulSoup(arq.read(), "html.parser")

        for linha in soup.select("table#tabela-dados tbody tr"):
            cols = linha.find_all("td")
            if cols and cols[0].get_text(strip=True) == nome_alvo:
                linha.decompose()
                break

        with open(self.caminho, "w", encoding="utf-8") as arq:
            arq.write(str(soup.prettify()))


# ==============================================================================
# 3. HIERARQUIA DE ORIENTAÇÃO A OBJETOS + POLIMORFISMO
# ==============================================================================
class ElementoAtlas:
    def __init__(self, nome, icone):
        self.nome = nome
        self.icone = icone

    def gerar_grafico_barras(self, valores, titulo, sufixo="%", colorir_elementos=True):
        fig, ax = plt.subplots(figsize=(6.5, 3.4))
        fig.patch.set_alpha(0.0)
        ax.set_facecolor("#24103d")

        categorias = list(valores.index[::-1])
        numeros = list(valores.values[::-1])

        if colorir_elementos:
            cores = [CORES_SIGNOS.get(cat, "#facc15") for cat in categorias]
        else:
            cores = "#facc15"

        barras = ax.barh(categorias, numeros, color=cores, edgecolor="#fef08a", height=0.62)
        ax.set_title(titulo, color="#fde047", fontsize=11, fontweight="bold", pad=10)
        ax.tick_params(colors="#f3e8ff", labelsize=9)
        ax.set_xlim(0, max(numeros) * 1.22 if len(numeros) > 0 else 10)

        for spine in ax.spines.values():
            spine.set_color("#6b21a8")

        for barra in barras:
            largura = barra.get_width()
            ax.text(
                largura + (max(numeros) * 0.02),
                barra.get_y() + barra.get_height() / 2,
                f"{largura:.1f}{sufixo}",
                va="center",
                color="#fef08a",
                fontsize=8.5,
                fontweight="bold"
            )

        plt.tight_layout()
        return fig

    def exibir_analise(self, df):
        raise NotImplementedError("Subclasses devem implementar exibir_analise()")


class Continente(ElementoAtlas):
    def __init__(self, nome):
        super().__init__(nome, "🌍")

    def exibir_analise(self, df):
        filtrado = df[df["Continente"] == self.nome]
        st.subheader(f"{self.icone} Panorama Astral — {self.nome}")

        if filtrado.empty:
            st.warning("Ainda não há registros para este continente.")
            return

        contagem = filtrado["Signo"].value_counts()
        porcentagens = (contagem / len(filtrado)) * 100
        media_fama = filtrado["Tempo até Fama (anos)"].mean()

        c1, c2, c3 = st.columns(3)
        c1.metric("Signo Líder", f"✦ {porcentagens.index[0]}", f"{porcentagens.iloc[0]:.1f}%")
        c2.metric("Média até a Fama", f"{media_fama:.1f} anos")
        c3.metric("Total Cadastrado", len(filtrado))

        st.pyplot(self.gerar_grafico_barras(porcentagens, f"Ranking de Signos em {self.nome} (%)", "%", True))
        st.dataframe(filtrado[["Nome", "Setor", "Signo", "Tempo até Fama (anos)"]], hide_index=True)


class Setor(ElementoAtlas):
    def __init__(self, nome):
        super().__init__(nome, "✦")

    def exibir_analise(self, df):
        filtrado = df[df["Setor"] == self.nome]
        st.subheader(f"{self.icone} Ranking Astral do Setor: {self.nome}")

        if filtrado.empty:
            st.warning("Ainda não há registros para este setor.")
            return

        contagem = filtrado["Signo"].value_counts()
        porcentagens = (contagem / len(filtrado)) * 100
        media_fama = filtrado["Tempo até Fama (anos)"].mean()

        c1, c2, c3 = st.columns(3)
        c1.metric("Signo mais Famoso", f"☀ {porcentagens.index[0]}", f"{porcentagens.iloc[0]:.1f}%")
        c2.metric("Tempo Médio até Fama", f"{media_fama:.1f} anos")
        c3.metric("Continentes", filtrado["Continente"].nunique())

        st.pyplot(self.gerar_grafico_barras(porcentagens, f"Signos predominantes em {self.nome} (%)", "%", True))
        st.dataframe(filtrado[["Nome", "Continente", "Signo", "Tempo até Fama (anos)"]], hide_index=True)


class Signo(ElementoAtlas):
    def __init__(self, nome):
        super().__init__(nome, "♈")

    def exibir_analise(self, df):
        filtrado = df[df["Signo"] == self.nome]
        st.subheader(f"{self.icone} Raio-X do Signo de {self.nome}")

        if filtrado.empty:
            st.warning("Ainda não há registros para este signo.")
            return

        por_cont = filtrado["Continente"].value_counts()
        media_fama = filtrado["Tempo até Fama (anos)"].mean()

        c1, c2, c3 = st.columns(3)
        c1.metric("Continente Forte", por_cont.index[0])
        c2.metric("Setor Principal", filtrado["Setor"].value_counts().index[0])
        c3.metric("Média até Fama", f"{media_fama:.1f} anos")

        st.pyplot(self.gerar_grafico_barras(por_cont, f"Quantidade de famosos de {self.nome} por Continente", " pessoas", False))
        st.dataframe(filtrado[["Nome", "Continente", "Setor", "Tempo até Fama (anos)"]], hide_index=True)


# ==============================================================================
# 4. INTERFACE STREAMLIT: CAPA (SOL DOURADO) + PAINEL COM 4 ABAS
# ==============================================================================
if "tela" not in st.session_state:
    st.session_state.tela = "capa"

leitor = LeitorHTML("continentes.html")
df_atlas = leitor.carregar_dataframe()

if st.session_state.tela == "capa":
    st.markdown("""
    <div style="text-align: center; padding-top: 15px;">
        <svg width="230" height="230" viewBox="0 0 500 500" xmlns="http://www.w3.org/2000/svg"
             style="filter: drop-shadow(0 0 22px rgba(250, 204, 21, 0.7));">
            <defs>
                <g id="raio-dourado">
                    <path d="M 241,164 C 234,132 256,105 245,72 C 240,54 247,38 250,24 C 253,38 260,54 255,72 C 244,105 266,132 259,164 Z"
                          fill="rgba(250, 204, 21, 0.25)" stroke="#facc15" stroke-width="2"/>
                </g>
            </defs>
            <g>
                <use href="#raio-dourado" transform="rotate(0 250 250)"/>
                <use href="#raio-dourado" transform="rotate(30 250 250)"/>
                <use href="#raio-dourado" transform="rotate(60 250 250)"/>
                <use href="#raio-dourado" transform="rotate(90 250 250)"/>
                <use href="#raio-dourado" transform="rotate(120 250 250)"/>
                <use href="#raio-dourado" transform="rotate(150 250 250)"/>
                <use href="#raio-dourado" transform="rotate(180 250 250)"/>
                <use href="#raio-dourado" transform="rotate(210 250 250)"/>
                <use href="#raio-dourado" transform="rotate(240 250 250)"/>
                <use href="#raio-dourado" transform="rotate(270 250 250)"/>
                <use href="#raio-dourado" transform="rotate(300 250 250)"/>
                <use href="#raio-dourado" transform="rotate(330 250 250)"/>
            </g>
            <g stroke="#fde047" fill="none" stroke-linecap="round">
                <circle cx="250" cy="250" r="85" fill="#2e1052" stroke-width="3"/>
                <path d="M 205,232 Q 222,219 240,229" stroke-width="2.2"/>
                <path d="M 260,229 Q 278,219 295,232" stroke-width="2.2"/>
                <circle cx="224" cy="242" r="5" fill="#fde047"/>
                <circle cx="276" cy="242" r="5" fill="#fde047"/>
                <path d="M 248,233 Q 246,251 243,260 Q 250,264 257,260" stroke-width="2"/>
                <path d="M 235,278 Q 250,289 265,278" stroke-width="2"/>
            </g>
        </svg>
        <p style="color: #fde047; letter-spacing: 6px; font-size: 1.1rem;">♈ ♉ ♊ ♋ ♌ ♍ ♎ ♏ ♐ ♑ ♒ ♓</p>
        <h1 style="font-size: 3.3rem; margin-bottom: 5px;">ATLAS ASTRAL</h1>
        <p style="color: #ddd6fe; font-size: 1.05rem; margin-bottom: 24px;">
            Análise de Signos, Continentes, Setores e Tempo até a Fama
        </p>
    </div>
    """, unsafe_allow_html=True)

    c_esq, c_centro, c_dir = st.columns([2, 1, 2])
    with c_centro:
        if st.button("✦ Iniciar Exploração ✦"):
            st.session_state.tela = "explorar"
            st.rerun()

else:
    topo1, topo2 = st.columns([4, 1])
    topo1.title("☀️ Atlas Astral")
    if topo2.button("← Voltar à Capa"):
        st.session_state.tela = "capa"
        st.rerun()

    aba1, aba2, aba3, aba4 = st.tabs(["🌍 Continentes", "✦ Setores", "♈ Signos & Tempo de Fama", "➕ Gerenciar Dados"])

    # --- ABA 1: CONTINENTES ---
    with aba1:
        modo = st.radio("Modo de visualização:", ["Analisar 1 Continente", "Comparar 2 Continentes"], horizontal=True)
        if modo == "Analisar 1 Continente":
            escolha = st.selectbox("Selecione o Continente:", CONTINENTES_PADRAO)
            Continente(escolha).exibir_analise(df_atlas)
        else:
            sel1, sel2 = st.columns(2)
            cont_a = sel1.selectbox("Continente A:", CONTINENTES_PADRAO, index=0)
            cont_b = sel2.selectbox("Continente B:", CONTINENTES_PADRAO, index=1)
            col_a, col_b = st.columns(2)
            with col_a:
                Continente(cont_a).exibir_analise(df_atlas)
            with col_b:
                Continente(cont_b).exibir_analise(df_atlas)

    # --- ABA 2: SETORES ---
    with aba2:
        setor_escolhido = st.selectbox("Escolha um Setor para ver o Ranking de Signos:", SETORES_PADRAO)
        Setor(setor_escolhido).exibir_analise(df_atlas)

    # --- ABA 3: SIGNOS & TEMPO ATÉ A FAMA ---
    with aba3:
        st.subheader("Panorama Geral dos 12 Signos")
        st.caption("Cores por Elemento: Vermelho = Fogo | Verde = Terra | Azul = Água | Lilás = Ar")

        if not df_atlas.empty:
            g1, g2 = st.columns(2)
            with g1:
                ranking_freq = (df_atlas["Signo"].value_counts() / len(df_atlas)) * 100
                st.pyplot(ElementoAtlas("Geral", "✦").gerar_grafico_barras(
                    ranking_freq, "Frequência dos Signos na Base (%)", "%", True
                ))
            with g2:
                ranking_tempo = df_atlas.groupby("Signo")["Tempo até Fama (anos)"].mean().sort_values(ascending=True)
                st.pyplot(ElementoAtlas("Tempo", "⏳").gerar_grafico_barras(
                    ranking_tempo, "Média de Anos até Alcançar a Fama (Menor → Maior)", " anos", True
                ))

            st.divider()
            signos_disp = sorted(df_atlas["Signo"].unique())
            signo_escolhido = st.selectbox("Escolha um Signo para detalhar:", signos_disp)
            Signo(signo_escolhido).exibir_analise(df_atlas)

    # --- ABA 4: GERENCIAR DADOS NO HTML ---
    with aba4:
        col_add, col_rem = st.columns(2)
        with col_add:
            st.subheader("Cadastrar Nova Personalidade")
            with st.form("form_cadastro"):
                novo_nome = st.text_input("Nome completo")
                nova_data = st.text_input("Data de Nascimento (DD/MM/AAAA)", placeholder="Ex: 15/08/1990")
                novo_ano_fama = st.number_input("Ano em que ficou famoso(a)", min_value=1, max_value=2026, value=2015)
                novo_cont = st.selectbox("Continente", CONTINENTES_PADRAO)
                novo_setor = st.selectbox("Setor", SETORES_PADRAO)
                enviado = st.form_submit_button("Salvar no continentes.html")

                if enviado:
                    try:
                        leitor.adicionar_registro(novo_nome, nova_data, novo_ano_fama, novo_cont, novo_setor)
                        st.success(f"{novo_nome} adicionado(a) com sucesso!")
                        st.rerun()
                    except Exception as erro:
                        st.error(f"Erro nos dados informados: {erro}")

        with col_rem:
            st.subheader("Remover Registro")
            if not df_atlas.empty:
                alvo = st.selectbox("Selecione o nome para excluir:", sorted(df_atlas["Nome"].unique()))
                if st.button("Excluir do HTML"):
                    leitor.remover_registro(alvo)
                    st.warning(f"{alvo} removido(a).")
                    st.rerun()
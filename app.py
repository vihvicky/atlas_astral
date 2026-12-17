import streamlit as st

from capa import mostrar_capa
from estilo import aplicar_estilo
from leitor_html import LeitorHTML
from modelos import Continente, ElementoAtlas, Setor, Signo

st.set_page_config(page_title="Atlas Astral", page_icon="✦", layout="wide")
aplicar_estilo()

if "explorar" not in st.session_state:
    st.session_state.explorar = False

# --- TELA 1: CAPA ---
if not st.session_state.explorar:
    mostrar_capa()

# --- TELA 2: PAINEL INTERATIVO ---
else:
    leitor = LeitorHTML("continentes.html")
    df = leitor.carregar_dataframe()

    topo_esq, topo_dir = st.columns([4.8, 1])
    with topo_esq:
        st.title("Atlas Astral")
        st.caption(f"Base atual: {len(df)} personalidades analisadas • Fogo (Coral) | Terra (Esmeralda) | Ar (Dourado) | Água (Safira)")
    with topo_dir:
        st.markdown("<div class='btn-voltar' style='margin-top: 14px; text-align: right;'>", unsafe_allow_html=True)
        if st.button("← Voltar"):
            st.session_state.explorar = False
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    aba1, aba2, aba3, aba4 = st.tabs([
        "🌍 Comparar Continentes",
        "🎭 Análise por Setor",
        "⏳ Signos & Tempo até a Fama",
        "⚙️ Gerenciar Personalidades",
    ])

    with aba1:
        st.subheader("Comparação Astrológica entre Continentes")
        continentes = sorted(df["Continente"].unique())
        col1, col2 = st.columns(2)
        with col1:
            cont_a = st.selectbox("Selecione o 1º Continente:", continentes, index=0)
            st.pyplot(Continente(cont_a, df).grafico_signos())
        with col2:
            idx_b = 1 if len(continentes) > 1 else 0
            cont_b = st.selectbox("Selecione o 2º Continente:", continentes, index=idx_b)
            st.pyplot(Continente(cont_b, df).grafico_signos())

    with aba2:
        st.subheader("Predominância de Signos por Área de Atuação")
        setor_escolhido = st.selectbox("Escolha uma área profissional:", sorted(df["Setor"].unique()))
        obj_setor = Setor(setor_escolhido, df)
        col_graf, col_lista = st.columns([1.3, 1])
        with col_graf:
            st.pyplot(obj_setor.grafico_signos())
        with col_lista:
            st.markdown(f"**Personalidades em {setor_escolhido}:**")
            st.dataframe(
                obj_setor.filtrar_dados()[["Nome", "Signo", "Continente", "Anos até a Fama"]],
                use_container_width=True,
                hide_index=True,
            )

    with aba3:
        st.subheader("Média de Anos até a Fama por Signo")
        base_calc = ElementoAtlas("Geral", df)
        media_fama = df.groupby("Signo")["Anos até a Fama"].mean().round(1).sort_values()
        st.pyplot(base_calc.gerar_grafico_barras(media_fama, "Idade Média ao Alcançar a Fama (em anos)", "Anos"))

        st.markdown("---")
        st.subheader("🔍 Explorar por Signo e Continente")
        f1, f2 = st.columns(2)
        with f1:
            signo_esc = st.selectbox("Escolha o Signo:", sorted(df["Signo"].unique()))
        with f2:
            cont_filtro = st.selectbox("Filtrar Continente:", ["Todos"] + sorted(df["Continente"].unique()))

        df_filtrado = df if cont_filtro == "Todos" else df[df["Continente"] == cont_filtro]
        obj_signo = Signo(signo_esc, df_filtrado)
        if obj_signo.filtrar_dados().empty:
            st.warning("Nenhuma personalidade encontrada para essa combinação.")
        else:
            c_graf, c_tab = st.columns([1.2, 1])
            with c_graf:
                st.pyplot(obj_signo.grafico_setores())
            with c_tab:
                st.dataframe(
                    obj_signo.filtrar_dados()[["Nome", "Setor", "Continente", "Anos até a Fama"]],
                    use_container_width=True,
                    hide_index=True,
                )

    with aba4:
        st.subheader("Gerenciar Personalidades no Banco HTML")

        if "msg_sucesso" in st.session_state:
            st.success(st.session_state.pop("msg_sucesso"))

        acao = st.radio(
            "Escolha uma ação:",
            ["➕ Cadastrar", "✏️ Alterar", "🗑️ Excluir"],
            horizontal=True,
        )

        continentes_padrao = sorted(
            set(["América", "Europa", "Ásia", "África", "Oceania"] + list(df["Continente"].unique()))
        )
        setores_existentes = sorted(df["Setor"].unique())
        mapa_setores = {s.strip().lower(): s for s in setores_existentes}

        # --- CADASTRAR ---
        if acao == "➕ Cadastrar":
            nome = st.text_input("Nome completo:", key="cad_nome")
            c_a, c_b = st.columns(2)
            with c_a:
                nascimento = st.text_input("Data de Nascimento (DD/MM/AAAA):", placeholder="Ex: 15/03/1990", key="cad_nasc")
                continente = st.selectbox("Continente:", continentes_padrao, key="cad_cont")
            with c_b:
                ano_fama = st.number_input("Ano em que alcançou a fama:", min_value=-3000, max_value=2026, value=2015, key="cad_ano")
                setor_opcao = st.selectbox("Setor / Profissão:", setores_existentes + ["Outros"], key="cad_setor_opt")

            novo_setor = ""
            if setor_opcao == "Outros":
                novo_setor = st.text_input("Digite o nome do novo setor:", placeholder="Ex: Influenciadores, Arquitetos...", key="cad_novo_setor")

            if st.button("Salvar no Atlas Astral", type="primary", key="btn_cad"):
                nome_limpo = nome.strip()
                if setor_opcao == "Outros":
                    setor_dig = novo_setor.strip()
                    setor_final = mapa_setores.get(setor_dig.lower(), setor_dig.capitalize()) if setor_dig else ""
                else:
                    setor_final = setor_opcao

                if not nome_limpo or not nascimento.strip() or not setor_final:
                    st.warning("Preencha todos os campos antes de salvar.")
                elif nome_limpo.lower() in df["Nome"].str.strip().str.lower().values:
                    st.warning(f"{nome_limpo} já está cadastrado(a) no Atlas Astral.")
                else:
                    try:
                        leitor.adicionar_registro(nome_limpo, nascimento.strip(), ano_fama, continente, setor_final)
                        st.session_state.msg_sucesso = f"{nome_limpo} foi adicionado(a) com sucesso ao setor '{setor_final}'!"
                        st.rerun()
                    except Exception as erro:
                        st.error(f"Verifique a data no formato DD/MM/AAAA. Detalhe: {erro}")

        # --- ALTERAR ---
        elif acao == "✏️ Alterar":
            nomes_disponiveis = sorted(df["Nome"].unique())
            escolhido = st.selectbox("Selecione a personalidade que deseja alterar:", nomes_disponiveis, key="edit_select")
            dados = leitor.buscar_registro(escolhido)

            if dados:
                novo_nome = st.text_input("Nome completo:", value=dados["nome"], key=f"edit_nome_{escolhido}")
                c_a, c_b = st.columns(2)
                with c_a:
                    nova_nasc = st.text_input("Data de Nascimento (DD/MM/AAAA):", value=dados["nascimento"], key=f"edit_nasc_{escolhido}")
                    idx_cont = continentes_padrao.index(dados["continente"]) if dados["continente"] in continentes_padrao else 0
                    novo_cont = st.selectbox("Continente:", continentes_padrao, index=idx_cont, key=f"edit_cont_{escolhido}")
                with c_b:
                    ano_seguro = min(max(dados["ano_fama"], -3000), 2026)
                    novo_ano = st.number_input("Ano em que alcançou a fama:", min_value=-3000, max_value=2026, value=ano_seguro, key=f"edit_ano_{escolhido}")
                    idx_setor = setores_existentes.index(dados["setor"]) if dados["setor"] in setores_existentes else 0
                    setor_edit_opt = st.selectbox("Setor / Profissão:", setores_existentes + ["Outros"], index=idx_setor, key=f"edit_setor_{escolhido}")

                setor_edit_novo = ""
                if setor_edit_opt == "Outros":
                    setor_edit_novo = st.text_input("Digite o nome do novo setor:", key=f"edit_novo_setor_{escolhido}")

                if st.button("Salvar Alterações", type="primary", key="btn_edit"):
                    nome_final = novo_nome.strip()
                    if setor_edit_opt == "Outros":
                        setor_dig = setor_edit_novo.strip()
                        setor_final = mapa_setores.get(setor_dig.lower(), setor_dig.capitalize()) if setor_dig else ""
                    else:
                        setor_final = setor_edit_opt

                    nomes_existentes = df["Nome"].str.strip().str.lower().values
                    if not nome_final or not nova_nasc.strip() or not setor_final:
                        st.warning("Preencha todos os campos antes de salvar.")
                    elif nome_final.lower() != escolhido.strip().lower() and nome_final.lower() in nomes_existentes:
                        st.warning(f"Já existe outra personalidade chamada {nome_final} no Atlas Astral.")
                    else:
                        try:
                            leitor.editar_registro(escolhido, nome_final, nova_nasc.strip(), novo_ano, novo_cont, setor_final)
                            st.session_state.msg_sucesso = f"Dados de {nome_final} atualizados com sucesso!"
                            st.rerun()
                        except Exception as erro:
                            st.error(f"Verifique a data no formato DD/MM/AAAA. Detalhe: {erro}")

        # --- EXCLUIR ---
        elif acao == "🗑️ Excluir":
            nomes_disponiveis = sorted(df["Nome"].unique())
            alvo_excluir = st.selectbox("Selecione a personalidade que deseja excluir:", nomes_disponiveis, key="del_select")
            st.warning(f"Atenção: esta ação removerá **{alvo_excluir}** permanentemente do arquivo `continentes.html`.")

            if st.button("Confirmar Exclusão", type="primary", key="btn_del"):
                try:
                    leitor.excluir_registro(alvo_excluir)
                    st.session_state.msg_sucesso = f"{alvo_excluir} foi removido(a) do Atlas Astral."
                    st.rerun()
                except Exception as erro:
                    st.error(f"Não foi possível excluir: {erro}")
                    
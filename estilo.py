import base64
from pathlib import Path
import streamlit as st


def carregar_imagem_base64(caminho):
    """Carrega imagens locais em base64 para embutir na interface."""
    arquivo = Path(caminho)
    if arquivo.exists():
        return base64.b64encode(arquivo.read_bytes()).decode()
    return ""


def aplicar_estilo():
    """Aplica o tema roxo vivo com constelações, tipografia dourada e botões."""
    fundo_b64 = carregar_imagem_base64("fundo_constelacoes.png")

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;800&family=Cormorant+Garamond:wght@400;600&display=swap');

        .stApp {{
            background-color: #2B1055;
            background-image: linear-gradient(rgba(43, 16, 85, 0.42), rgba(30, 10, 62, 0.52)), url("data:image/png;base64,{fundo_b64}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
            color: #F4EFE6;
            font-family: 'Cormorant Garamond', serif;
        }}

        .block-container {{
            padding-top: 1.4rem !important;
            padding-bottom: 1rem !important;
        }}

        h1 {{
            font-family: 'Cinzel', serif !important;
            color: #F3D17A !important;
            letter-spacing: 2px;
        }}

        h2, h3 {{
            font-family: 'Cinzel', serif !important;
            color: #F5E6C4 !important;
            letter-spacing: 1px;
            font-size: 1.45rem !important;
        }}

        @keyframes girarSol {{
            from {{ transform: translate(-50%, -50%) rotate(0deg); }}
            to   {{ transform: translate(-50%, -50%) rotate(360deg); }}
        }}

        .capa-container {{
            position: relative;
            min-height: 410px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 20px;
            overflow: visible;
        }}

        .sol-giratorio {{
            position: absolute;
            top: 52%;
            left: 50%;
            width: 600px !important;
            height: 600px !important;
            max-width: none !important;
            object-fit: contain;
            opacity: 0.28;
            animation: girarSol 65s linear infinite;
            pointer-events: none;
            z-index: 0;
            filter: drop-shadow(0 0 26px rgba(243, 209, 122, 0.35));
        }}

        .capa-conteudo {{
            position: relative;
            z-index: 2;
        }}

        .signos-faixa {{
            display: flex;
            justify-content: center;
            gap: 10px;
            margin-bottom: 10px;
            flex-wrap: wrap;
        }}

        .signo-badge {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 26px;
            height: 26px;
            border-radius: 6px;
            background: rgba(43, 16, 85, 0.72);
            border: 1px solid rgba(243, 209, 122, 0.55);
            color: #F3D17A;
            font-size: 0.9rem;
        }}

        .titulo-brilhante {{
            font-family: 'Cinzel', serif !important;
            font-size: 3.4rem !important;
            font-weight: 800 !important;
            color: #F6D884 !important;
            margin: 0 0 8px 0 !important;
            letter-spacing: 5px !important;
            text-shadow:
                0 0 18px rgba(243, 209, 122, 0.75),
                0 3px 16px rgba(0, 0, 0, 0.85);
        }}

        /* Botão principal dourado (capa - Iniciar Exploração) */
        button[kind="primary"],
        button[data-testid="baseButton-primary"] {{
            background: linear-gradient(135deg, #CFA949 0%, #F3D17A 100%) !important;
            color: #160B2E !important;
            font-family: 'Cinzel', serif !important;
            font-weight: 800 !important;
            font-size: 1rem !important;
            border: 1px solid #FFF3C4 !important;
            border-radius: 30px !important;
            padding: 0.6rem 2rem !important;
            box-shadow: 0 0 20px rgba(243, 209, 122, 0.45) !important;
            transition: 0.3s !important;
        }}

        button[kind="primary"]:hover,
        button[data-testid="baseButton-primary"]:hover {{
            transform: scale(1.03) !important;
            box-shadow: 0 0 28px rgba(243, 209, 122, 0.85) !important;
        }}

        /* Botão discreto roxo translúcido (← Voltar nas abas internas) */
        button[kind="secondary"],
        button[data-testid="baseButton-secondary"] {{
            background: rgba(43, 16, 85, 0.45) !important;
            color: #E8D7B0 !important;
            font-family: 'Cinzel', serif !important;
            border: 1px solid rgba(243, 209, 122, 0.35) !important;
            border-radius: 24px !important;
            box-shadow: none !important;
            font-size: 0.85rem !important;
            font-weight: 600 !important;
            padding: 0.35rem 1.1rem !important;
        }}

        button[kind="secondary"]:hover,
        button[data-testid="baseButton-secondary"]:hover {{
            background: rgba(74, 29, 136, 0.70) !important;
            border-color: #F3D17A !important;
            transform: none !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
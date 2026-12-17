import base64
import streamlit as st


def _gerar_sol_base64():
    """Gera o Sol celestial dourado (raios retos + ondulados) em SVG e converte em Base64."""
    raios = []

    for i in range(12):
        ang_reto = i * 30
        ang_onda = i * 30 + 15

        # Raio longo reto com dois tons de dourado (efeito gravura/3D)
        raios.append(
            f'<g transform="rotate({ang_reto} 300 300)">'
            f'<polygon points="287,196 300,18 300,196" fill="#FDE6A4" opacity="0.95"/>'
            f'<polygon points="300,196 300,18 313,196" fill="#B88628" opacity="0.95"/>'
            f'</g>'
        )

        # Raio médio ondulado (chama solar clássica)
        raios.append(
            f'<path d="M 290,196 C 276,158 308,122 294,88 C 290,74 295,64 300,54 '
            f'C 302,68 300,76 304,88 C 318,124 292,160 310,196 Z" '
            f'fill="url(#chamaSol)" opacity="0.88" transform="rotate({ang_onda} 300 300)"/>'
        )

    raios_str = "".join(raios)

    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600">'
        '<defs>'
        '<radialGradient id="auraSol" cx="50%" cy="50%" r="50%">'
        '<stop offset="0%" stop-color="#FFF3C4" stop-opacity="0.55"/>'
        '<stop offset="55%" stop-color="#F3D17A" stop-opacity="0.20"/>'
        '<stop offset="100%" stop-color="#F3D17A" stop-opacity="0"/>'
        '</radialGradient>'
        '<radialGradient id="discoSol" cx="50%" cy="50%" r="50%">'
        '<stop offset="0%" stop-color="#FFF7D6" stop-opacity="0.95"/>'
        '<stop offset="60%" stop-color="#F3D17A" stop-opacity="0.88"/>'
        '<stop offset="100%" stop-color="#B88628" stop-opacity="0.85"/>'
        '</radialGradient>'
        '<linearGradient id="chamaSol" x1="0%" y1="0%" x2="0%" y2="100%">'
        '<stop offset="0%" stop-color="#FFF3C4"/>'
        '<stop offset="100%" stop-color="#C89B3C"/>'
        '</linearGradient>'
        '</defs>'
        '<circle cx="300" cy="300" r="290" fill="url(#auraSol)"/>'
        f'{raios_str}'
        '<circle cx="300" cy="300" r="146" fill="none" stroke="#F3D17A" stroke-width="1.5" stroke-dasharray="5 7" opacity="0.65"/>'
        '<circle cx="300" cy="300" r="122" fill="none" stroke="#FFF3C4" stroke-width="1.2" opacity="0.55"/>'
        '<circle cx="300" cy="300" r="106" fill="url(#discoSol)" stroke="#FFF3C4" stroke-width="2.5"/>'
        '<circle cx="300" cy="300" r="88" fill="none" stroke="#4A2511" stroke-width="1.5" opacity="0.40"/>'
        '<circle cx="300" cy="300" r="68" fill="none" stroke="#FFF3C4" stroke-width="1.5" opacity="0.75"/>'
        '<circle cx="300" cy="300" r="42" fill="none" stroke="#4A2511" stroke-width="1.2" stroke-dasharray="3 4" opacity="0.35"/>'
        '</svg>'
    )

    return base64.b64encode(svg.encode("utf-8")).decode("utf-8")


def mostrar_capa():
    """Exibe a tela inicial com o Sol celestial dourado gigante girando atrás do título."""
    sol_b64 = _gerar_sol_base64()

    css_capa = (
        "<style>"
        "@keyframes girarSolCapa {"
        "from { transform: translate(-50%, -50%) rotate(0deg); }"
        "to { transform: translate(-50%, -50%) rotate(360deg); }"
        "}"
        ".stMarkdown, [data-testid='stMarkdownContainer'] { overflow: visible !important; }"
        ".capa-hero-v2 {"
        "position: relative; min-height: 460px; display: flex; flex-direction: column;"
        "align-items: center; justify-content: center; text-align: center;"
        "overflow: visible !important; padding: 20px 10px 40px 10px;"
        "}"
        ".sol-hero-v2 {"
        "position: absolute !important; top: 52% !important; left: 50% !important;"
        "width: 540px !important; height: 540px !important;"
        "max-width: none !important; max-height: none !important;"
        "opacity: 0.42 !important; pointer-events: none !important; z-index: 0 !important;"
        "filter: drop-shadow(0 0 28px rgba(243, 209, 122, 0.45)) !important;"
        "animation: girarSolCapa 90s linear infinite !important;"
        "}"
        ".conteudo-hero-v2 { position: relative; z-index: 2; }"
        ".signos-hero-v2 {"
        "display: flex; justify-content: center; gap: 14px; flex-wrap: wrap;"
        "margin-bottom: 10px; font-size: 1.35rem; color: #F3D17A;"
        "text-shadow: 0 2px 10px rgba(0, 0, 0, 0.85);"
        "}"
        ".titulo-hero-v2 {"
        "font-family: 'Cinzel', serif !important;"
        "font-size: clamp(2.8rem, 5.5vw, 4.4rem) !important;"
        "font-weight: 800 !important; letter-spacing: 0.12em !important;"
        "color: #F7DC88 !important; margin: 6px 0 14px 0 !important;"
        "text-shadow: 0 4px 20px rgba(15, 5, 35, 0.95), 0 0 28px rgba(243, 209, 122, 0.55) !important;"
        "}"
        ".subtitulo-hero-v2 {"
        "font-size: 1.25rem; color: #FFF8E7; max-width: 550px; margin: 0 auto;"
        "line-height: 1.45; text-shadow: 0 2px 12px rgba(10, 4, 24, 0.95);"
        "}"
        "</style>"
    )
    st.markdown(css_capa, unsafe_allow_html=True)

    signos_html = "".join(
        f"<span>{s}</span>"
        for s in ["♈", "♉", "♊", "♋", "♌", "♍", "♎", "♏", "♐", "♑", "♒", "♓"]
    )

    html_capa = (
        '<div class="capa-hero-v2">'
        f'<img src="data:image/svg+xml;base64,{sol_b64}" class="sol-hero-v2" alt="Sol Astral">'
        '<div class="conteudo-hero-v2">'
        f'<div class="signos-hero-v2">{signos_html}</div>'
        '<h1 class="titulo-hero-v2">ATLAS ASTRAL</h1>'
        '<p class="subtitulo-hero-v2">Continentes, Setores e Constelações em um só mapa rumo ao sucesso mundial.</p>'
        '</div>'
        '</div>'
    )
    st.markdown(html_capa, unsafe_allow_html=True)

    st.markdown("<div style='margin-top: -78px; position: relative; z-index: 10;'>", unsafe_allow_html=True)
    b1, b2, b3 = st.columns([1.2, 1.4, 1.2])
    with b2:
        if st.button("✨ Iniciar Exploração", type="primary", use_container_width=True):
            st.session_state.explorar = True
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
    
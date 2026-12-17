# --- IMPORTS DA BIBLIOTECA PADRÃO ---
from datetime import datetime

# --- IMPORTS DE BIBLIOTECAS EXTERNAS ---
import matplotlib.pyplot as plt
import pandas as pd


class Personalidade:
    """Representa uma figura pública e calcula automaticamente seu signo e tempo até a fama."""

    def __init__(self, nome, nascimento, ano_fama, continente, setor):
        self.nome = nome.strip()
        self.nascimento = nascimento.strip()
        self.ano_fama = int(ano_fama)
        self.continente = continente.strip()
        self.setor = setor.strip()
        self.signo = self.calcular_signo()
        self.anos_ate_fama = self.calcular_tempo_fama()

    def calcular_signo(self):
        """Descobre o signo solar a partir da data de nascimento (DD/MM/AAAA)."""
        data = datetime.strptime(self.nascimento, "%d/%m/%Y")
        dia, mes = data.day, data.month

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

    def calcular_tempo_fama(self):
        """Calcula a idade aproximada em que a pessoa alcançou reconhecimento."""
        data = datetime.strptime(self.nascimento, "%d/%m/%Y")
        return max(0, self.ano_fama - data.year)

    def para_dicionario(self):
        """Converte os atributos do objeto para dicionário (usado no DataFrame do Pandas)."""
        return {
            "Nome": self.nome,
            "Nascimento": self.nascimento,
            "Ano de Fama": self.ano_fama,
            "Continente": self.continente,
            "Setor": self.setor,
            "Signo": self.signo,
            "Anos até a Fama": self.anos_ate_fama,
        }


class ElementoAtlas:
    """Classe base para análises visuais no Atlas Astral (aplica herança e polimorfismo)."""

    CORES_ELEMENTOS = {
        # Fogo (Coral Místico)
        "Áries": "#E06D75", "Leão": "#E06D75", "Sagitário": "#E06D75",
        # Terra (Esmeralda Suave)
        "Touro": "#4FB38B", "Virgem": "#4FB38B", "Capricórnio": "#4FB38B",
        # Ar (Dourado Âmbar)
        "Gêmeos": "#E8C568", "Libra": "#E8C568", "Aquário": "#E8C568",
        # Água (Safira Celeste)
        "Câncer": "#5B9BD5", "Escorpião": "#5B9BD5", "Peixes": "#5B9BD5",
    }

    def __init__(self, nome, df):
        self.nome = nome
        self.df = df

    def filtrar_dados(self):
        """Método sobrescrito pelas subclasses (polimorfismo)."""
        return self.df

    def gerar_grafico_barras(self, serie, titulo, xlabel):
        """Gera um gráfico de barras horizontais espaçado e padronizado com o tema escuro."""
        serie = serie.dropna()
        altura_fig = max(2.6, len(serie) * 0.30)
        fig, ax = plt.subplots(figsize=(7.5, altura_fig))
        fig.patch.set_alpha(0.0)
        ax.set_facecolor((0.12, 0.08, 0.24, 0.65))

        cores = [self.CORES_ELEMENTOS.get(item, "#E6B84C") for item in serie.index]
        barras = ax.barh(serie.index, serie.values, height=0.52, color=cores, edgecolor="#FFFFFF33")

        ax.set_title(titulo, color="#F6D365", fontsize=12, fontweight="bold", pad=14)
        ax.set_xlabel(xlabel, color="#EAE6F8", fontsize=10)
        ax.tick_params(colors="#EAE6F8", labelsize=9.5)
        ax.invert_yaxis()

        max_val = float(serie.max()) if len(serie) > 0 else 1.0
        ax.set_xlim(0, max_val * 1.16)

        for spine in ax.spines.values():
            spine.set_color("#FFFFFF33")

        for barra in barras:
            largura = float(barra.get_width())
            texto_val = f"{largura:.1f}" if not largura.is_integer() else f"{int(largura)}"
            ax.text(
                largura + (max_val * 0.02),
                barra.get_y() + barra.get_height() / 2,
                texto_val,
                va="center",
                color="#FFFFFF",
                fontsize=9,
                fontweight="bold",
            )

        plt.tight_layout()
        return fig


class Continente(ElementoAtlas):
    """Analisa a distribuição de signos dentro de um continente específico."""

    def filtrar_dados(self):
        return self.df[self.df["Continente"] == self.nome]

    def grafico_signos(self):
        dados = self.filtrar_dados()
        contagem = dados["Signo"].value_counts()
        return self.gerar_grafico_barras(
            contagem, f"Signos em Destaque — {self.nome}", "Quantidade de Personalidades"
        )


class Setor(ElementoAtlas):
    """Analisa quais signos predominam em uma área profissional."""

    def filtrar_dados(self):
        return self.df[self.df["Setor"] == self.nome]

    def grafico_signos(self):
        dados = self.filtrar_dados()
        contagem = dados["Signo"].value_counts()
        return self.gerar_grafico_barras(
            contagem, f"Signos no Setor: {self.nome}", "Quantidade de Personalidades"
        )


class Signo(ElementoAtlas):
    """Analisa as áreas de atuação e o tempo até a fama de um signo específico."""

    def filtrar_dados(self):
        return self.df[self.df["Signo"] == self.nome]

    def grafico_setores(self):
        dados = self.filtrar_dados()
        contagem = dados["Setor"].value_counts()
        return self.gerar_grafico_barras(
            contagem, f"Áreas mais Comuns para {self.nome}", "Quantidade de Personalidades"
        )
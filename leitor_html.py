# --- IMPORTS DE BIBLIOTECAS EXTERNAS ---
from bs4 import BeautifulSoup
import pandas as pd

# --- IMPORTS DO PROJETO ---
from modelos import Personalidade


class LeitorHTML:
    """Responsável por ler e atualizar a tabela de dados no arquivo continentes.html."""

    def __init__(self, caminho_html="continentes.html"):
        self.caminho_html = caminho_html

    def carregar_dataframe(self):
        """Extrai as linhas da tabela HTML, cria objetos Personalidade e retorna um DataFrame."""
        with open(self.caminho_html, "r", encoding="utf-8") as arquivo:
            soup = BeautifulSoup(arquivo.read(), "html.parser")

        tabela = soup.find("table", id="tabela-dados")
        personalidades = []

        if tabela:
            for linha in tabela.find("tbody").find_all("tr"):
                colunas = [td.get_text(strip=True) for td in linha.find_all("td")]
                if len(colunas) >= 5:
                    pessoa = Personalidade(
                        nome=colunas[0],
                        nascimento=colunas[1],
                        ano_fama=colunas[2],
                        continente=colunas[3],
                        setor=colunas[4],
                    )
                    personalidades.append(pessoa.para_dicionario())

        return pd.DataFrame(personalidades)

    def adicionar_registro(self, nome, nascimento, ano_fama, continente, setor):
        """Valida os dados via classe Personalidade e insere uma nova linha no continentes.html."""
        pessoa = Personalidade(nome, nascimento, ano_fama, continente, setor)

        with open(self.caminho_html, "r", encoding="utf-8") as arquivo:
            soup = BeautifulSoup(arquivo.read(), "html.parser")

        tbody = soup.find("table", id="tabela-dados").find("tbody")
        nova_linha = soup.new_tag("tr")

        for valor in [pessoa.nome, pessoa.nascimento, str(pessoa.ano_fama), pessoa.continente, pessoa.setor]:
            td = soup.new_tag("td")
            td.string = valor
            nova_linha.append(td)

        tbody.append(nova_linha)

        with open(self.caminho_html, "w", encoding="utf-8") as arquivo:
            arquivo.write(str(soup))

    def buscar_registro(self, nome_alvo):
        """Busca os dados de uma personalidade no HTML para preencher o formulário de edição."""
        with open(self.caminho_html, "r", encoding="utf-8") as arquivo:
            soup = BeautifulSoup(arquivo.read(), "html.parser")

        alvo = " ".join(nome_alvo.strip().lower().split())
        tabela = soup.find("table", id="tabela-dados")

        if tabela:
            for linha in tabela.find("tbody").find_all("tr"):
                colunas = [td.get_text(strip=True) for td in linha.find_all("td")]
                if len(colunas) >= 5 and " ".join(colunas[0].lower().split()) == alvo:
                    try:
                        ano = int(colunas[2])
                    except ValueError:
                        ano = 2000
                    return {
                        "nome": colunas[0],
                        "nascimento": colunas[1],
                        "ano_fama": ano,
                        "continente": colunas[3],
                        "setor": colunas[4],
                    }
        return None

    def editar_registro(self, nome_original, novo_nome, nascimento, ano_fama, continente, setor):
        """Valida via Personalidade e atualiza uma linha existente no continentes.html."""
        pessoa = Personalidade(novo_nome, nascimento, ano_fama, continente, setor)

        with open(self.caminho_html, "r", encoding="utf-8") as arquivo:
            soup = BeautifulSoup(arquivo.read(), "html.parser")

        alvo = " ".join(nome_original.strip().lower().split())
        tbody = soup.find("table", id="tabela-dados").find("tbody")
        alterou = False

        for linha in tbody.find_all("tr"):
            tds = linha.find_all("td")
            if len(tds) >= 5 and " ".join(tds[0].get_text(strip=True).lower().split()) == alvo:
                valores = [pessoa.nome, pessoa.nascimento, str(pessoa.ano_fama), pessoa.continente, pessoa.setor]
                for td, valor in zip(tds[:5], valores):
                    td.string = valor
                alterou = True
                break

        if not alterou:
            raise ValueError(f"Personalidade '{nome_original}' não encontrada no arquivo HTML.")

        with open(self.caminho_html, "w", encoding="utf-8") as arquivo:
            arquivo.write(str(soup))

    def excluir_registro(self, nome_alvo):
        """Remove a linha de uma personalidade do continentes.html."""
        with open(self.caminho_html, "r", encoding="utf-8") as arquivo:
            soup = BeautifulSoup(arquivo.read(), "html.parser")

        alvo = " ".join(nome_alvo.strip().lower().split())
        tbody = soup.find("table", id="tabela-dados").find("tbody")
        removeu = False

        for linha in tbody.find_all("tr"):
            tds = linha.find_all("td")
            if len(tds) >= 5 and " ".join(tds[0].get_text(strip=True).lower().split()) == alvo:
                linha.decompose()
                removeu = True
                break

        if not removeu:
            raise ValueError(f"Personalidade '{nome_alvo}' não encontrada no arquivo HTML.")

        with open(self.caminho_html, "w", encoding="utf-8") as arquivo:
            arquivo.write(str(soup))
            
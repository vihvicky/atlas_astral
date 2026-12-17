# Atlas Astral

Aplicação web interativa desenvolvida em Python com **Streamlit** e **BeautifulSoup** como projeto final de Programação Orientada a Objetos (POO). O sistema apresenta uma capa personalizada e permite explorar, comparar e analisar a relação entre signos, continentes, setores de atuação e tempo médio até a fama de diversas personalidades, além de gerenciar diretamente os registros armazenados em HTML.

## Funcionalidades

- **Capa personalizada:** tela inicial estilizada com ilustração do Sol codificada em Base64 e plano de fundo de constelações (`fundo_constelacoes.png`).
- **Leitura e organização de dados:** extração estruturada das personalidades cadastradas em `continentes.html` usando **BeautifulSoup**.
- **Análises e visualizações interativas:** comparação entre continentes, distribuição de signos por setor de atuação, cálculo da média de anos até a fama por signo, filtros combinados por signo e continente e exibição em tabelas.
- **Gerenciamento de Personalidades (CRUD):** interface integrada para **cadastrar**, **editar** e **excluir** registros diretamente no `continentes.html`.
- **Interface estilizada:** layout e identidade visual customizados via CSS/Python (`estilo.py`).

## Tecnologias Utilizadas

- **Python 3**
- **Streamlit** (interface web interativa e publicação no Streamlit Community Cloud)
- **BeautifulSoup4** (leitura, manipulação e gravação no arquivo HTML)

## Estrutura do Projeto

```text
atlas_astral/
├── app.py                    # Arquivo principal da aplicação Streamlit, análises e CRUD
├── capa.py                   # Tela inicial (capa) com ilustração do Sol em Base64
├── continentes.html          # Base de dados em HTML das personalidades por continente
├── estilo.py                 # Estilos visuais e personalização de CSS da interface
├── famosos_arch.txt        # Recurso visual utilizado no projeto
├── fundo_constelacoes.png    # Imagem de plano de fundo da aplicação
├── leitor_html.py            # Leitura, extração e gravação de dados no HTML (BeautifulSoup)
├── modelos.py                # Classes e estruturas de dados do sistema (POO)
├── readme.md                 # Documentação do repositório
└── requirements.txt          # Dependências do projeto
```

## Como Executar Localmente

### 1. Pré-requisitos
- Python 3 instalado (recomendado Python 3.10 ou superior).
- Bibliotecas listadas no `requirements.txt`.

### 2. Instalação das dependências
Clone o repositório (ou baixe os arquivos), abra o terminal na pasta do projeto (`atlas_astral`) e execute:

```bash
py -m pip install -r requirements.txt
```

*(Caso seu sistema use `python` em vez de `py`, execute `pip install -r requirements.txt`.)*

### 3. Executando a aplicação
Com todos os arquivos do projeto na mesma pasta do `app.py`, abra o terminal na pasta do projeto e execute:

```bash
py -m streamlit run app.py
```

*(Alternativa: `streamlit run app.py`.)*

O aplicativo abrirá automaticamente no navegador (por padrão em `http://localhost:8501`).

## Como Usar

- **Tela Inicial (Capa):** apresenta o Atlas Astral e dá acesso às áreas de análise e gerenciamento da aplicação.
- **Comparação entre Continentes:** permite selecionar dois continentes para comparar lado a lado os dados e a distribuição das personalidades.
- **Análise por Setor:** permite escolher uma área específica de atuação para visualizar a distribuição de signos naquele setor e consultar a tabela correspondente.
- **Média de Anos até a Fama por Signo:** exibe o comparativo da média de anos que as personalidades de cada signo levaram até alcançar a fama.
- **Explorar por Signo e Continente:** permite selecionar um signo específico para visualizar sua presença em todas as áreas, aplicar filtro por continente e consultar novamente a tabela detalhada dos registros.
- **Gerenciar Personalidades (CRUD):** permite cadastrar novas personalidades, alterar informações de registros existentes ou excluir itens, salvando todas as mudanças diretamente no arquivo `continentes.html`.

## Deploy

O projeto está estruturado para publicação direta no **Streamlit Community Cloud**, configurado na branch `main` com o arquivo principal `app.py`.

## O Que Deu Certo e Aprendizados

- Separar a aplicação em módulos (`app.py`, `capa.py`, `estilo.py`, `leitor_html.py` e `modelos.py`) facilitou a organização do código em POO e permitiu integrar as análises interativas e o CRUD completo sem sobrecarregar o arquivo principal.
- Durante o desenvolvimento, ajustamos a codificação em Base64 da ilustração do Sol na capa para evitar falhas de carregamento, a sincronização das edições feitas pela interface diretamente no `continentes.html` e a organização limpa do repositório para o deploy online.

## Diagrama de Classes

![Diagrama de Classes](<diagrama de classes.png>)

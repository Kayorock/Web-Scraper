# Projeto Python: Web Scraper de Notícias

Este projeto demonstra a capacidade de **automação** e **coleta de dados** (Web Scraping) usando Python. O script é projetado para extrair títulos e links de notícias de um portal web e salvar os resultados em um arquivo CSV.

## Habilidades Demonstradas

*   **Web Scraping:** Uso das bibliotecas `requests` para requisições HTTP e `BeautifulSoup` para análise (parsing) de HTML.
*   **Automação:** Criação de um script autônomo para coleta de dados.
*   **Manipulação de Dados:** Uso de `pandas` para estruturar e salvar os dados coletados em formato CSV.
*   **Tratamento de Erros:** Implementação de tratamento de exceções para requisições HTTP e parsing.

## Estrutura do Projeto

| Arquivo/Diretório | Descrição |
| :--- | :--- |
| `scraper.py` | Script principal que contém a lógica de scraping e salvamento em CSV. |
| `noticias_coletadas.csv` | Arquivo de saída gerado após a execução do script (contém os dados coletados). |
| `venv_scraper/` | Ambiente virtual Python com todas as dependências instaladas. |

## Como Executar

### Pré-requisitos

É necessário ter o Python 3 instalado.

### Passos

1.  **Navegue** até o diretório do projeto:
    ```bash
    cd python_portfolio/web_scraper
    ```

2.  **Ative o Ambiente Virtual** (as dependências já estão instaladas no ambiente `venv_scraper`):
    ```bash
    source ../../venv_scraper/bin/activate
    ```

3.  **Execute o Script de Scraping:**
    ```bash
    python scraper.py
    ```

O script irá imprimir o progresso no console e, ao final, criará o arquivo `noticias_coletadas.csv` no mesmo diretório com os dados coletados.

## Nota Importante

O Web Scraping depende da estrutura HTML do site alvo. Se o site (`https://g1.globo.com/` neste exemplo) mudar seu código-fonte, o seletor CSS (`feed-post-link`) pode precisar ser ajustado. Este projeto demonstra a **metodologia** de scraping.

Este projeto é excelente para demonstrar habilidades em automação, coleta de dados e uso de bibliotecas externas.

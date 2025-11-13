import requests
from bs4 import BeautifulSoup
import pandas as pd
import csv
import os

# URL do site de notícias para scraping (Exemplo: G1)
# Nota: O scraping de sites reais pode ser instável devido a mudanças na estrutura HTML.
# Este exemplo é baseado em uma estrutura comum de sites de notícias.
URL = "https://g1.globo.com/"
OUTPUT_FILE = "noticias_coletadas.csv"

def scrape_news(url):
    """
    Coleta títulos e links de notícias de uma página web.
    """
    print(f"Iniciando scraping em: {url}")
    
    try:
        # 1. Fazer a requisição HTTP
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Levanta exceção para códigos de status ruins (4xx ou 5xx)
        
        # 2. Parsear o conteúdo HTML
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # 3. Encontrar os elementos das notícias
        # Tentativa de encontrar links de notícias comuns em sites como o G1
        # A classe pode variar, este é um exemplo de seletor CSS comum para links de notícias
        news_elements = soup.find_all('a', class_='feed-post-link') 
        
        if not news_elements:
            # Tenta um seletor mais genérico se o primeiro falhar
            news_elements = soup.find_all('a', href=True)
            print("Aviso: Seletor específico falhou. Usando seletor genérico (todos os links).")
            
        news_data = []
        
        for element in news_elements:
            title = element.text.strip()
            link = element.get('href')
            
            # Filtra links vazios ou irrelevantes e garante que o link seja absoluto
            if title and link and len(title) > 10:
                if not link.startswith('http'):
                    link = url.rstrip('/') + link
                
                news_data.append({
                    'titulo': title,
                    'link': link
                })
                
        print(f"Scraping concluído. {len(news_data)} itens coletados.")
        return news_data
        
    except requests.exceptions.RequestException as e:
        print(f"Erro ao fazer a requisição HTTP: {e}")
        return []
    except Exception as e:
        print(f"Ocorreu um erro durante o scraping: {e}")
        return []

def save_to_csv(data, filename):
    """
    Salva os dados coletados em um arquivo CSV.
    """
    if not data:
        print("Nenhum dado para salvar.")
        return

    # Garante que o arquivo seja salvo no diretório do script
    file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
    
    try:
        df = pd.DataFrame(data)
        df.to_csv(file_path, index=False, encoding='utf-8', quoting=csv.QUOTE_NONNUMERIC)
        print(f"Dados salvos com sucesso em: {filename}")
    except Exception as e:
        print(f"Erro ao salvar para CSV: {e}")

if __name__ == "__main__":
    # 1. Coletar os dados
    collected_data = scrape_news(URL)
    
    # 2. Salvar os dados
    save_to_csv(collected_data, OUTPUT_FILE)
    
    print("\nProcesso de Web Scraping finalizado.")

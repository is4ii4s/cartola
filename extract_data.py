#!/usr/bin/env python3
"""
Script para extrair dados de jogadores e confrontos do arquivo jogadores.html
Gera dois arquivos CSV:
1. jogadores.csv - com informações dos jogadores
2. confrontos.csv - com lista única de confrontos
"""

import re
import csv
from bs4 import BeautifulSoup
import os

def extract_team_from_url(url):
    """Extrai o código do time da URL do escudo"""
    match = re.search(r'/escudos/([A-Z]+)/', url)
    return match.group(1) if match else ''

def extract_status_from_img(img_src):
    """Extrai o status do jogador da URL da imagem"""
    if 'provavel' in img_src:
        return 'Provável'
    elif 'duvida' in img_src:
        return 'Dúvida'
    elif 'suspenso' in img_src:
        return 'Suspenso'
    elif 'lesionado' in img_src:
        return 'Lesionado'
    elif 'nulo' in img_src:
        return 'Nulo'
    else:
        return 'Desconhecido'

def extract_price(price_text):
    """Extrai o preço do texto"""
    match = re.search(r'C\$\s*([\d.,]+)', price_text)
    if match:
        return match.group(1).replace(',', '.')
    return ''

def main():
    # Lê o arquivo HTML
    with open('jogadores.html', 'r', encoding='utf-8') as file:
        html_content = file.read()
    
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Lista para armazenar dados dos jogadores
    jogadores_data = []
    
    # Lista para armazenar confrontos únicos
    confrontos_set = set()
    
    # Busca todos os cards de jogadores
    player_cards = soup.find_all('div', class_='player-card')
    
    for card in player_cards:
        try:
            # Extrai posição
            posicao_elem = card.find('span', class_='player-posicao')
            posicao = posicao_elem.text.strip() if posicao_elem else ''
            
            # Extrai nome do jogador
            nome_elem = card.find('h3', class_='player-apelido')
            nome = nome_elem.text.strip() if nome_elem else ''
            
            # Extrai status
            status_img = card.find('img', class_='status-image')
            status = extract_status_from_img(status_img['src']) if status_img and status_img.get('src') else ''
            
            # Extrai preço
            price_elems = card.find_all('p')
            preco = ''
            for p in price_elems:
                if 'C$' in p.get_text():
                    preco_text = p.get_text()
                    match = re.search(r'C\$\s*([\d.,]+)', preco_text)
                    if match:
                        preco = match.group(1).replace(',', '.')
                    break
            
            # Extrai confronto
            escudos_confronto = card.find_all('img', class_='escudo-confronto')
            confronto = ''
            if len(escudos_confronto) >= 2:
                time_casa = extract_team_from_url(escudos_confronto[0]['src'])
                time_fora = extract_team_from_url(escudos_confronto[1]['src'])
                confronto = f"{time_casa} x {time_fora}"
                
                # Adiciona confronto ao set (sem repetições)
                confrontos_set.add(confronto)
            
            # Adiciona dados do jogador à lista
            jogadores_data.append({
                'posicao': posicao,
                'nome': nome,
                'status': status,
                'preco': preco,
                'confronto': confronto
            })
            
        except Exception as e:
            print(f"Erro ao processar card do jogador: {e}")
            continue
    
    # Gera CSV dos jogadores
    with open('jogadores.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['posicao', 'nome', 'status', 'preco', 'confronto']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for jogador in jogadores_data:
            writer.writerow(jogador)
    
    # Gera CSV dos confrontos únicos
    confrontos_list = sorted(list(confrontos_set))
    with open('confrontos.csv', 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['confronto'])
        for confronto in confrontos_list:
            writer.writerow([confronto])
    
    print(f"Arquivos gerados com sucesso!")
    print(f"- jogadores.csv: {len(jogadores_data)} jogadores extraídos")
    print(f"- confrontos.csv: {len(confrontos_list)} confrontos únicos extraídos")
    
    # Mostra alguns exemplos
    print("\nPrimeiros 5 jogadores:")
    for i, jogador in enumerate(jogadores_data[:5]):
        print(f"{i+1}. {jogador}")
    
    print("\nPrimeiros 5 confrontos:")
    for i, confronto in enumerate(confrontos_list[:5]):
        print(f"{i+1}. {confronto}")

if __name__ == "__main__":
    main()
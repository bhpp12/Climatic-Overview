# TPCD - Trabalho Final (AP3) - Monitoramento Climático

Este projeto é uma aplicação web interativa desenvolvida em Python com a biblioteca Streamlit. O sistema consome a API da OpenWeatherMap para fornecer dados climáticos em tempo real, previsões futuras e análise de qualidade do ar.

## Equipe
* BRUNO HENRIQUE PACHECO PRUDENCIO
* FRANCISCA IVNA COELHO LOIOLA
* JOSUE PEIXE SILVA
* JUAN BRYAN ARAUJO LIMA

## Funcionalidades Implementadas
O sistema atende aos requisitos do trabalho, integrando as seguintes funcionalidades:

1.  Busca Inteligente: Localização de cidades via Geocoding API.
2.  Clima Atual: Exibição de temperatura, sensação térmica, umidade e condição climática.
3.  Qualidade do Ar: Indicador visual (com emojis e escala de cores) da poluição do ar via Air Pollution API.
4.  Previsão de 5 Dias: Gráfico interativo de temperatura e tabela detalhada com dados a cada 3 horas (5 Day Forecast API).
5.  Geolocalização Visual: Mapa interativo mostrando a localização exata da cidade buscada.
6.  Interface Personalizada: Tema escuro e responsivo para melhor experiência do usuário.

## Tecnologias Utilizadas
* Python 
* Streamlit (Interface Web)
* Pandas (Manipulação de Dados)
* Requests (Consumo de API)
* Plotly/Altair (Gráficos nativos do Streamlit)

---

## Guia de Instalação e Execução

Siga os passos abaixo para executar o projeto.

### 1. Pré-requisitos
Certifique-se de ter o Python instalado em seu computador.

### 2. Instalação das Dependências
Abra o terminal na pasta do projeto e execute no terminal os seguintes comandos na ordem indicada para instalar todas as bibliotecas necessárias automaticamente e executar o codigo:

pip install -r requirements.txt 
(Se python não estiver instalado no caminho use: py -m pip install -r requirements.txt )

python -m streamlit run app.py
(Se python não estiver instalado no caminho use: py -m streamlit run app.py )

Caso não funcione verifique que você esta no diretório correto executando:
cd "TPCD 2025.2 AP3"



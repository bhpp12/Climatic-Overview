import streamlit as st
import pandas as pd
from backend import WeatherService

# --- Configuração da Página ---
st.set_page_config(page_title="Monitoramento Climático", layout="wide")

# Estilos CSS
st.markdown("""
    <style>
    div[data-testid="stMetric"] {
        background-color: #262730;
        border: 1px solid #444;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.3);
    }
    </style>
    """, unsafe_allow_html=True)


# Aqui criamos "gavetas" na memória para guardar o nome da cidade E os dados
if "cidade_busca" not in st.session_state:
    st.session_state.cidade_busca = "Fortaleza"
if "dados_climaticos" not in st.session_state:
    st.session_state.dados_climaticos = None # Começa vazio

# --- Barra Lateral ---
st.sidebar.title("Configurações")
api_key = st.sidebar.text_input("Insira sua API Key", type="password")
st.sidebar.markdown("---")

dado_selecionado = st.sidebar.selectbox(
    "Selecione o dado para o gráfico:",
    ("Temperatura (°C)", "Sensação Térmica (°C)", "Umidade (%)")
)

# --- Área Principal ---
cidade_input = st.text_input("Digite o nome da cidade:", st.session_state.cidade_busca)

# === PARTE 1: LÓGICA DE BUSCA ===
if st.button("Buscar Previsão"):
    st.session_state.cidade_busca = cidade_input # Atualiza nome
    
    if not api_key:
        st.warning("Por favor, insira uma chave de API válida na barra lateral.")
    else:
        servico = WeatherService(api_key)
        
        try:
            with st.spinner("Consultando dados na API..."):
                # 1. Busca Lat/Lon
                lat, lon = servico.buscar_coordenadas(cidade_input)
                
                if lat is not None:
                    # 2. Busca Clima e Poluição
                    clima_atual = servico.buscar_clima_atual(lat, lon)
                    poluicao_aqi = servico.buscar_poluicao(lat, lon)
                    
                    # 3. Busca Previsão
                    df_previsao = servico.buscar_previsao_5_dias(lat, lon)
                    
                    # === O GRANDE TRUQUE ===
                    # Salvamos TUDO na memória (session_state)
                    # Assim, os dados sobrevivem mesmo se a página recarregar
                    st.session_state.dados_climaticos = {
                        "cidade": cidade_input,
                        "lat": lat,
                        "lon": lon,
                        "clima_atual": clima_atual,
                        "poluicao_aqi": poluicao_aqi,
                        "df_previsao": df_previsao
                    }
                else:
                    st.error("Cidade não encontrada. Verifique a grafia.")
                    st.session_state.dados_climaticos = None # Limpa dados antigos se errar
                    
        except Exception as e:
            st.error("Erro de conexão.")
            st.caption(f"Detalhes: {e}")

# === PARTE 2: LÓGICA DE EXIBIÇÃO (Roda sempre que tiver dados na memória) ===
# Essa parte está FORA do if st.button. Ela verifica se existe algo salvo.
if st.session_state.dados_climaticos is not None:
    
    # Recuperamos os dados da memória
    dados = st.session_state.dados_climaticos
    clima = dados["clima_atual"]
    df = dados["df_previsao"]
    
    if clima:
        st.title(f"Clima em {dados['cidade']}")
        
        # Colunas de Métricas
        col1, col2, col3, col4 = st.columns(4)
        
        temp = clima.get('main', {}).get('temp')
        feels = clima.get('main', {}).get('feels_like')
        hum = clima.get('main', {}).get('humidity')
        
        col1.metric("Temperatura", f"{temp} °C")
        col2.metric("Sensação", f"{feels} °C")
        col3.metric("Umidade", f"{hum}%")
        
        # Poluição
        aqi = dados["poluicao_aqi"]
        texto_poluicao = "Desconhecido"
        if aqi == 1: texto_poluicao = "🟢 Boa"
        elif aqi == 2: texto_poluicao = "🟡 Razoável"
        elif aqi == 3: texto_poluicao = "🟠 Moderada"
        elif aqi == 4: texto_poluicao = "🔴 Ruim"
        elif aqi == 5: texto_poluicao = "🟣 Péssima"
        
        col4.metric("Qualidade do Ar", texto_poluicao)
        
        st.write(f"Condição: {clima['weather'][0]['description'].capitalize()}")
        
        # Mapa
        st.subheader("Localização")
        st.map(pd.DataFrame({'lat': [dados['lat']], 'lon': [dados['lon']]}))
        
        # Gráfico e Tabela
        if not df.empty:
            st.subheader(f"Previsão de {dado_selecionado} (5 Dias)")
            
            # Como essa parte roda fora do botão, quando você troca o 'dado_selecionado'
            # o Streamlit apenas repinta o gráfico instantaneamente usando o 'df' da memória!
            st.line_chart(df, x="Data/Hora", y=dado_selecionado)
            
            with st.expander("Ver dados detalhados (Tabela)", expanded=True):
                st.dataframe(df)
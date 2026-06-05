import streamlit as st
import requests
import google.generativeai as genai
from datetime import datetime
from gtts import gTTS
import os

# 1. Configuração da Página
st.set_page_config(page_title="Risco Orbital com IA", page_icon="🛰️", layout="wide")
st.title("🛰️ Monitoramento de Risco Orbital & IA")
st.write("POC desenvolvida para a Global Solution - Integração NASA API + Gemini + Áudio")

# 2. Configuração da Chave da API na Barra Lateral
st.sidebar.header("⚙️ Configurações do Sistema")
api_key = st.sidebar.text_input("Cole sua API Key do Google Gemini:", type="password")
st.sidebar.caption("Obtenha sua chave gratuita em: aistudio.google.com")

# 3. Botão de Ação
if st.button("Buscar Dados e Gerar Análise com IA"):
    if not api_key:
        st.warning("⚠️ Por favor, insira a sua API Key do Gemini na barra lateral esquerda antes de iniciar.")
    else:
        st.info("Conectando aos servidores da NASA...")
        
        hoje = datetime.now().strftime("%Y-%m-%d")
        url = f"https://api.nasa.gov/neo/rest/v1/feed?start_date={hoje}&end_date={hoje}&api_key=DEMO_KEY"
        
        try:
            # Extração de Dados
            resposta = requests.get(url)
            dados = resposta.json()
            objetos = dados.get("near_earth_objects", {}).get(hoje, [])
            quantidade = len(objetos)
            
            # Dashboard Analítico
            st.subheader("📊 Painel Executivo de Monitoramento")
            
            
            maior_diametro = 0
            maior_velocidade = 0
            texto_para_ia = f"Dados astronômicos do dia {hoje}:\n"
            
            for obj in objetos:
                diametro = obj.get("estimated_diameter", {}).get("kilometers", {}).get("estimated_diameter_max", 0)
                velocidade = float(obj.get("close_approach_data", [])[0].get("relative_velocity", {}).get("kilometers_per_hour", "0"))
                
                if diametro > maior_diametro:
                    maior_diametro = diametro
                if velocidade > maior_velocidade:
                    maior_velocidade = velocidade

            # Limita a IA a analisar os 5 primeiros 
            for obj in objetos[:5]:
                nome = obj.get("name")
                perigoso = obj.get("is_potentially_hazardous_asteroid")
                diametro = obj.get("estimated_diameter", {}).get("kilometers", {}).get("estimated_diameter_max", 0)
                velocidade = float(obj.get("close_approach_data", [])[0].get("relative_velocity", {}).get("kilometers_per_hour", "0"))
                texto_para_ia += f"- Asteroide {nome}: {diametro:.2f}km, {velocidade:.2f} km/h. Perigoso: {perigoso}.\n"

            # (Previsto vs Realizado)
            col1, col2, col3 = st.columns(3)
            media_esperada = 5 # Meta estática simulada para comparação
            diferenca = quantidade - media_esperada
            
            col1.metric("Objetos Detectados (Realizado)", f"{quantidade}", f"{diferenca} vs Previsto ({media_esperada})", delta_color="inverse")
            col2.metric("Maior Diâmetro Detectado", f"{maior_diametro:.2f} km")
            col3.metric("Velocidade Máxima", f"{maior_velocidade:.2f} km/h")
            
            st.divider()
            
            # IA Generativa e NLP
            st.info("🧠 A Inteligência Artificial está analisando os dados orbitais...")
            genai.configure(api_key=api_key)
            
            nome_modelo = None
            for m in genai.list_models():
                if 'generateContent' in m.supported_generation_methods:
                    nome_modelo = m.name
                    break
            
            if nome_modelo:
                modelo = genai.GenerativeModel(nome_modelo)
                prompt = f"""
                Você é um especialista em defesa planetária. 
                Analise os seguintes dados da NASA sobre asteroides próximos à Terra hoje:
                {texto_para_ia}
                Escreva um boletim de alerta curto e direto (máximo de 2 parágrafos) em português, explicando se há motivos para preocupação. Evite formatações complexas.
                """
                
                resposta_ia = modelo.generate_content(prompt)
                texto_boletim = resposta_ia.text
                
                st.subheader("🤖 Boletim de Alerta Gerado por IA:")
                st.write(texto_boletim)
                
                # Acessibilidade com API Congnitva
                st.info("🔊 Gerando versão em áudio do boletim (Acessibilidade)...")
                texto_limpo = texto_boletim.replace("*", "") 
                
                tts = gTTS(text=texto_limpo, lang='pt', tld='com.br')
                arquivo_audio = "alerta.mp3"
                tts.save(arquivo_audio)
                
                # Exibe o player de áudio na tela
                st.audio(arquivo_audio, format="audio/mp3")
                
        except Exception as e:
            st.error(f"Ocorreu um erro: {e}")
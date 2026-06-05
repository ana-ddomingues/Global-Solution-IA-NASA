# 🛰️ FIAP - Faculdade de Informática e Administração Paulista

<p align="center">
<a href="https://www.fiap.com.br/"><img src="assets/logo-fiap.png" alt="FIAP - Faculdade de Informática e Administração Paulista" border="0" width="40%" height="40%"></a>
</p>

### Nome do grupo
Grupo 13

## 👨‍🎓 Integrantes: 
- [Ana Beatriz Duarte Domingues](https://www.linkedin.com/in/) - **RM**: 560302
- [Junior Rodrigues da Silva](https://www.linkedin.com/in/jrsilva051/) - **RM**: 559451
- [Carlos Emilio Castillo Estrada](https://www.linkedin.com/in/) - **RM**: 559855

**Turma:** 2TIAO

## 🎬 Vídeo Demonstrativo (Pitch)
**[🔗 Clique aqui para assistir ao Pitch e Demonstração Técnica no YouTube](https://youtu.be/cs63kQynGPs?si=tTBza21vDVJkaZM6)**

## 📄 Documentação Completa
**[🔗 Clique aqui para acessar o Relatório Técnico em PDF](docs/Global_Solution.pdf)**

---

## 📌 Descrição do Projeto
Esta Prova de Conceito (POC) foi desenvolvida para atender ao desafio da Nova Economia Espacial proposto na Global Solution. O projeto consiste em um pipeline de dados desenvolvido em Python que consome informações em tempo real da API pública da NASA (NeoWs). 

O sistema implementa uma camada de **Inteligência Artificial Generativa** (Google Gemini) para interpretar dados brutos de asteroides próximos à Terra e redigir boletins de alerta através de **Processamento de Linguagem Natural (NLP)**. Como diferencial técnico, a POC inclui um painel executivo com métricas de tolerância de risco (Previsto vs. Realizado) e sintetização de voz cognitiva (gTTS) para garantir acessibilidade ao monitoramento.

---

## 📁 Estrutura de Pastas do Repositório

O projeto está organizado da seguinte maneira para facilitar a manutenção e escalabilidade:

* **`assets/`**: Armazena arquivos estáticos essenciais para a interface e documentação, como a logotipo da FIAP e o diagrama de arquitetura do sistema.
* **`docs/`**: Contém a documentação formal do projeto, incluindo o relatório técnico em formato PDF com os resultados da Prova de Conceito.
* **`src/`**: Diretório principal do código-fonte. Contém o arquivo `app.py`, que abriga toda a lógica do painel executivo em Streamlit, a integração com a API da NASA e a chamada para o LLM do Google Gemini.
* **`requirements.txt`**: Lista todas as bibliotecas e dependências do Python (como `streamlit`, `requests`, `google-generativeai` e `gTTS`) necessárias para rodar a aplicação localmente.

--- 

### 🏗️ Arquitetura do Sistema
![Diagrama de Arquitetura da Solução](assets/arquitetura.png)

## 🛠️ Tecnologias Utilizadas
* **Python 3.8+:** Linguagem central do ecossistema.
* **Streamlit:** Criação do painel executivo visual (Front-end web).
* **API REST (NASA NeoWs):** Extração de dados astronômicos em tempo real.
* **Google Gemini (LLM):** Motor de interpretação de dados e geração de NLP.
* **gTTS (Google Text-to-Speech):** Síntese de áudio automático para acessibilidade.

## 🚀 Como Rodar a Aplicação Localmente

### 1. Pré-requisitos
* Ter o Python instalado.
* Obter uma chave gratuita (API Key) no [Google AI Studio](https://aistudio.google.com/).

### 2. Execução Passo a Passo

No terminal de comando, execute:

```bash
# Clone este repositório
git clone [https://github.com/ana-ddomingues/Global-Solution-IA-NASA.git](https://github.com/ana-ddomingues/Global-Solution-IA-NASA.git)

# Acesse a pasta do projeto
cd Global-Solution-IA-NASA

# Inicie o painel executivo
streamlit run src/app.py
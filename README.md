# SaySeek - Painel Educacional para Estudos de Segurança

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue.svg" alt="Python 3.x">
  <img src="https://img.shields.io/badge/Flask-Framework-green.svg" alt="Flask">
  <img src="https://img.shields.io/badge/Status-Educacional-orange.svg" alt="Status">
</p>

> **⚠️ AVISO LEGAL E ÉTICO:** Este projeto foi desenvolvido **EXCLUSIVAMENTE** para fins educacionais, testes de penetração autorizados e estudos em ambientes controlados. O uso deste software para acessar dispositivos sem o consentimento explícito do proprietário é **ILEGAL**. Os desenvolvedores não assumem qualquer responsabilidade pelo uso indevido desta ferramenta.

O **SaySeek** é uma ferramenta de demonstração de segurança que combina técnicas de engenharia social com captura de dados do navegador. Ele simula um painel de "Recuperação de Conta" para demonstrar como invasores podem obter acesso à webcam, localização exata (GPS) e endereço IP de um alvo através de permissões concedidas no navegador.

---

## 🚀 Funcionalidades

O SaySeek oferece um conjunto completo de ferramentas para demonstração de vulnerabilidades:

*   **Captura de Webcam (SayCheese):** Tira fotos silenciosas a cada 2 segundos após a permissão ser concedida.
*   **Geolocalização Precisa (Seeker):** Captura latitude, longitude e precisão usando a API de Geolocalização do HTML5, gerando links diretos para o Google Maps.
*   **Coleta de IP:** Registra o endereço IP público do alvo.
*   **Painel de Administração Web:** Uma interface limpa e moderna para visualizar todos os dados capturados em tempo real.
*   **Integração de Túnel:** Suporte integrado para expor o servidor local para a internet usando Ngrok ou Serveo.
*   **Interface de Linha de Comando (CLI):** Menu interativo no terminal para gerenciar todas as funções da ferramenta.

---

## 🛠️ Pré-requisitos

Antes de instalar o SaySeek, certifique-se de ter os seguintes requisitos em seu sistema:

*   **Python 3.x** instalado.
*   **Pip** (Gerenciador de pacotes do Python).
*   **Ngrok** (Opcional, mas recomendado para testes externos).
*   **Git** (Para clonar o repositório, caso aplicável).

---

## 💻 Instalação e Configuração

Abaixo estão as instruções detalhadas para configurar o ambiente no **Windows** e no **Kali Linux**.

### 🪟 Guia para Windows

1.  **Instalar o Python:**
    *   Baixe o Python 3 em [python.org](https://www.python.org/downloads/).
    *   Durante a instalação, **marque a caixa "Add Python to PATH"** (Adicionar Python ao PATH).

2.  **Preparar o Projeto:**
    *   Extraia os arquivos do projeto para uma pasta de sua preferência (ex: `C:\SaySeek`).
    *   Abra o **Prompt de Comando (CMD)** ou **PowerShell** e navegue até a pasta:
        ```cmd
        cd C:\Caminho\Para\SaySeek
        ```

3.  **Instalar Dependências:**
    *   O projeto requer o framework Flask. Instale-o usando o pip:
        ```cmd
        pip install flask
        ```

4.  **Configurar o Ngrok (Para acesso externo):**
    *   Crie uma conta em [ngrok.com](https://ngrok.com/) e baixe a versão para Windows.
    *   Extraia o arquivo `ngrok.exe` e coloque-o **dentro da mesma pasta** do projeto SaySeek.
    *   Autentique o Ngrok com seu token (encontrado no painel do Ngrok):
        ```cmd
        ngrok config add-authtoken SEU_TOKEN_AQUI
        ```

### 🐉 Guia para Kali Linux (e baseados em Debian/Ubuntu)

1.  **Atualizar o Sistema e Instalar o Python:**
    *   Abra o terminal e execute:
        ```bash
        sudo apt update
        sudo apt install python3 python3-pip python3-venv -y
        ```

2.  **Preparar o Projeto:**
    *   Navegue até o diretório onde os arquivos foram extraídos:
        ```bash
        cd /caminho/para/SaySeek
        ```

3.  **Criar um Ambiente Virtual (Recomendado no Linux):**
    *   Para evitar conflitos de pacotes, crie e ative um ambiente virtual:
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

4.  **Instalar Dependências:**
    *   Com o ambiente virtual ativado, instale o Flask:
        ```bash
        pip3 install flask
        ```

5.  **Configurar o Ngrok (Para acesso externo):**
    *   Baixe e instale o Ngrok via terminal:
        ```bash
        curl -s https://ngrok-agent.s3.amazonaws.com/ngrok.asc | sudo tee /etc/apt/keyrings/ngrok.asc >/dev/null
        echo "deb [signed-by=/etc/apt/keyrings/ngrok.asc] https://ngrok-agent.s3.amazonaws.com buster main" | sudo tee /etc/apt/sources.list.d/ngrok.list
        sudo apt update
        sudo apt install ngrok
        ```
    *   Autentique com seu token:
        ```bash
        ngrok config add-authtoken SEU_TOKEN_AQUI
        ```

---

## 🎯 Como Usar

Com o ambiente configurado, iniciar o SaySeek é simples:

1.  **Inicie o script principal:**
    *   No Windows: `python sayseek.py`
    *   No Linux: `python3 sayseek.py`

2.  **Menu Principal:**
    Você verá um menu interativo com as seguintes opções:
    *   `[1]` **Iniciar Ataque COMPLETO:** Inicia o servidor Flask local na porta 5000.
    *   `[2]` **Ver Dados Capturados:** Exibe no terminal as informações coletadas.
    *   `[3]` **Abrir Painel Admin:** Abre a interface web (`http://localhost:5000/admin`) para visualização amigável.
    *   `[4]` **Iniciar Ngrok:** Cria um túnel seguro para expor a porta 5000 para a internet.
    *   `[5]` **Iniciar Serveo:** Alternativa ao Ngrok usando túnel SSH.
    *   `[6]` **Testar Câmera:** Verifica se a captura local está funcionando.
    *   `[7]` **Limpar Todos os Dados:** Apaga fotos e logs capturados.

3.  **Fluxo de Execução:**
    *   Selecione a opção `1` para iniciar o servidor.
    *   Selecione a opção `4` (ou `5`) para gerar um link público.
    *   Envie o link gerado para o dispositivo de teste.
    *   Acesse o Painel Admin (opção `3`) para monitorar os resultados.

---

## 📁 Estrutura de Diretórios

Para o correto funcionamento, a estrutura do projeto deve ser mantida da seguinte forma:

```text
SaySeek/
├── sayseek.py             # Script principal (CLI)
├── server_completo.py     # Servidor backend (Flask)
├── README.md              # Este arquivo
├── ngrok.exe              # (Apenas Windows) Executável do Ngrok
├── templates/
│   └── attack.html        # Página de phishing/captura
└── data/                  # Diretório gerado automaticamente
    ├── locations.json     # Log de localizações e IPs
    └── photos/            # Imagens capturadas da webcam
```

---

## 🛡️ Como se Proteger

Este projeto ilustra a importância de estar atento às permissões concedidas no navegador. Para se proteger contra ataques semelhantes:

1.  **Verifique a URL:** Nunca conceda permissões de câmera ou localização a sites desconhecidos ou suspeitos.
2.  **Gerencie Permissões:** Revise regularmente as permissões concedidas nas configurações do seu navegador.
3.  **Use Capas para Webcam:** Uma barreira física é a proteção mais eficaz contra capturas indesejadas.
4.  **Desconfie de "Recuperações de Conta":** Serviços legítimos raramente exigem acesso à webcam para recuperar senhas.

---
*Desenvolvido para fins de conscientização em Segurança da Informação.*

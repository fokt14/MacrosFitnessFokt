# MacrosFitnessFokt

O MacrosFitnessFokt é um bot de Telegram para acompanhamento de macronutrientes. Através de visão computacional (Google Gemini 3.5 Flash Lite), o bot analisa fotografias de refeições, extrai as calorias e macros, e guarda os dados localmente num ficheiro JSON para monitorização diária das metas nutricionais.

## Funcionalidades Principais

* **Registo por Imagem:** Extração automática de Calorias, Proteína, Hidratos e Gordura a partir de fotos.
* **Contexto Textual:** Suporte para legendas que refinam a precisão matemática da IA (ex: "150g de frango e arroz").
* **Registo Local:** Armazenamento diário em formato JSON.
* **Relatórios:** Comando `/resumo` para comparar o consumo atual com as metas definidas.
## Stack Tecnológica

* Python 3
* `python-telegram-bot` (Telegram API)
* `google-genai` (Google AI Studio)
* `python-dotenv` (Variáveis de ambiente)

## Alojamento (PythonAnywhere)

O bot está desenhado para correr num ambiente *cloud* gratuito como o PythonAnywhere.

1. **Upload:** Coloca os ficheiros `bot.py`, `dados_nutricao.json` e `.env` no teu diretório no PythonAnywhere.
2. **Dependências:** Abre uma consola Bash e instala os pacotes necessários:
   ```bash
   pip install python-telegram-bot google-genai python-dotenv --user
   ```
3. **Execução:** Na consola Bash, navega para a pasta do projeto e inicia o bot:
   ```bash
   python3 bot.py
   ```
   *Nota: O processo continuará a correr em segundo plano após fechar o separador do browser.*

## Instalação Local (Para Desenvolvimento)

```bash
git clone https://github.com/o-teu-user/NutriBot.git
cd NutriBot
python -m venv env #LINUX
source env/bin/activate #LINUX 
pip install python-telegram-bot google-genai python-dotenv
```

Configura as chaves `TELEGRAM_BOT_TOKEN` e `GOOGLE_API_KEY` num ficheiro `.env` e corre o `bot.py`:

```bash
python bot.py
```

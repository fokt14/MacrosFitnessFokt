import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes,MessageHandler, filters
from google import genai
import json
from datetime import datetime

METAS = {"calorias": 2950, "proteina": 155, "hidratos": 400, "gordura": 80}
FICHEIRO_DADOS = "dados_nutricao.json"

def load_data():
    try:
        with open(FICHEIRO_DADOS, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_data(data):
    with open(FICHEIRO_DADOS, "w") as f:
        json.dump(data, f, indent=4)

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hey! server is running brev")
    
    
async def handle_picture(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Analysing the picture...")
    
    photo_file = await update.message.photo[-1].get_file()
    photo_path = "temp_photo.jpg"
    await photo_file.download_to_drive(photo_path)
    
    if update.message.caption:
        caption = update.message.caption
    else:
        caption = "No caption..."
        
    prompt = "Analisa os macronutrientes desta refeição. Responde EXCLUSIVAMENTE e APENAS com um objeto JSON válido contendo as chaves 'calorias', 'proteina', 'hidratos' e 'gordura'. Não incluas qualquer texto antes ou depois das chavetas."
    
    image_google = client.files.upload(file=photo_path)
    response = client.models.generate_content(
    model='gemini-3.5-flash-lite',
    contents=[prompt, caption, image_google]
    )
    

    text_ai = response.text
    print(f"DEBUG IA: {text_ai}")
    
    try:
        beginning = text_ai.find('{')
        end = text_ai.rfind('}') + 1
    
        if beginning != -1 and end != 0:
            clean_text = text_ai[beginning:end]
            macros = json.loads(clean_text)
        else:
            raise ValueError("Não encontrei as chavetas do JSON.")
    
    except Exception as e:
        print(f"Erro a interpretar JSON: {e}")
        await update.message.reply_text("A IA respondeu num formato estranho e não consegui extrair os números. Tenta mandar a foto outra vez.")
        return 
    
    today = datetime.now().strftime("%Y-%m-%d")
    data = load_data()
    if today not in data:
        data[today] = {"calorias": 0, "proteina": 0, "hidratos": 0, "gordura": 0}
    
    data[today]["calorias"] += macros.get("calorias", macros.get("calorias", 0))
    data[today]["proteina"] += macros.get("proteina", macros.get("proteina", 0))
    data[today]["hidratos"] += macros.get("hidratos", macros.get("hidratos", 0))
    data[today]["gordura"] += macros.get("gordura", macros.get("gordura", 0))
    
    save_data(data)
    
    msg = (f"✅ *Refeição Registada!*\n\n"
       f"🍽️ *Nesta Refeição:*\n"
       f"🔥 Calorias: {macros.get('calorias', 0)} kcal\n"
       f"🥩 Proteína: {macros.get('proteina', 0)}g\n"
       f"🍚 Hidratos: {macros.get('hidratos', 0)}g\n"
       f"🥑 Gordura: {macros.get('gordura', 0)}g\n\n"
       f"📈 *O teu Total de Hoje:*\n"
       f"🔥 Calorias: {data[today]['calorias']} / {METAS['calorias']} kcal\n"
       f"🥩 Proteína: {data[today]['proteina']} / {METAS['proteina']}g")

    await update.message.reply_text(msg, parse_mode='Markdown')
    
    os.remove(photo_path)

async def daily_resume(update: Update, context: ContextTypes.DEFAULT_TYPE):
    today = datetime.now().strftime("%Y-%m-%d")
    data = load_data()
    if today not in data:
        await update.message.reply_text("Ainda não registaste nenhuma refeição hoje.")
        return
    
    consumed = data[today]
    
    msg = f"📊 *RESUMO DE HOJE*\n\n"
    msg += f"🔥 Calorias: {consumed['calorias']} / {METAS['calorias']} kcal\n"
    msg += f"🥩 Proteína: {consumed['proteina']} / {METAS['proteina']} g\n"
    msg += f"🍚 Hidratos: {consumed['hidratos']} / {METAS['hidratos']} g\n"
    msg += f"🥑 Gordura: {consumed['gordura']} / {METAS['gordura']} g\n"
    
    await update.message.reply_text(msg, parse_mode='Markdown')

if __name__ == '__main__':
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, handle_picture))
    app.add_handler(CommandHandler("resumo", daily_resume))
    
    print("bot online type /start")
    app.run_polling()
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from dotenv import load_dotenv
import os
from weather import buscar_clima
from currency import buscar_cotacao
from database import criar_tabela, criar_usuario, buscar_usuario

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    usuario = buscar_usuario(user_id)
    if usuario is None:
        criar_usuario(user_id)
        usuario = buscar_usuario(user_id)
    mensagem = f"""
👋 **Olá! Eu sou o DaylyInfoBot.**
Seu pequeno resumo diário de **clima e cotações**, direto no Telegram.

🌤️ **Clima**  
Consulte as condições atuais da sua cidade, temperatura, sensação térmica, máxima, mínima, umidade, vento e chance de chuva.

💰 **Cotações**  
Confira as principais cotações de moedas como dólar e euro.

📰 **Resumo diário**  
Receba automaticamente, no horário que escolher, um resumo completo com clima e cotações.

**Como começar?**
Primeiro, defina sua cidade usando /local.

Depois você pode usar:
/clima — previsão do tempo  
/cotacao — cotações  
/hoje — resumo completo  
/diario — configurar resumo diário  
/local — alterar sua cidade  
/ajuda — ver os comandos

🌤️ **DaylyInfoBot**  
*Informação útil, todos os dias.*
    """
    await update.message.reply_text(mensagem, parse_mode="Markdown")

async def clima(update, context):
    if not context.args:
        await update.message.reply_text(
            "📍 Informe uma cidade.\n\n"
            "Exemplo: /clima São Paulo"
        )
        return

    cidade = " ".join(context.args)

    dados = buscar_clima(cidade)

    mensagem = f"""
🌤️ Clima em {dados["nome"]} - {dados["pais"]}

🌡️ Temperatura: {dados["temperatura"]}°C
☁️ Condição: {dados["condicao"]}
🌧️ Chance de chuva: {dados["chance_chuva"]}%
💧 Umidade: {dados["umidade"]}%
"""

    await update.message.reply_text(mensagem)

async def cotacao(update, context):
    dados = buscar_cotacao()
    mensagem = f"""
💰 COTAÇÕES

🇺🇸 USD → R$~{dados["dolar"]}
🇪🇺 EUR → R$~{dados["euro"]}
"""
    await update.message.reply_text(mensagem)

async def hoje(update, context):
    dados1 = buscar_clima("São_Paulo")
    dados2 = buscar_cotacao()
    mensagem = f"""
🌤️ {dados1["data"]} — {dados1["nome"]}

━━━━━━━━━━━━━━

🌡️ CLIMA

{dados1["temperatura"]}°C
⬆️ {dados1["maxima"]}°C   ⬇️ {dados1["minima"]}°C
☁️ {dados1["condicao"]}
💧 {dados1["umidade"]}%
💨 {dados1["vento"]} km/h
🌧️ {dados1["chance_chuva"]}%

━━━━━━━━━━━━━━

💰 COTAÇÕES

🇺🇸 USD → R$~{dados2["dolar"]}
🇪🇺 EUR → R$~{dados2["euro"]}
"""
    await update.message.reply_text(mensagem)

async def ajuda(update, context):
    mensagem = """
🤖 DaylyInfoBot — Ajuda

/clima
Veja o clima da sua cidade.

/cotacao
Veja as principais cotações.

/hoje
Veja o resumo completo.

/local
Defina ou altere sua cidade.

/diario
Configure seu resumo diário.

/ajuda
Mostra esta mensagem.
"""
    
    await update.message.reply_text(mensagem)

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("clima", clima))
app.add_handler(CommandHandler("cotacao", cotacao))
app.add_handler(CommandHandler("hoje", hoje))
app.add_handler(CommandHandler("ajuda", ajuda))

criar_tabela()
app.run_polling()
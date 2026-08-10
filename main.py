from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, ConversationHandler, MessageHandler, filters
from dotenv import load_dotenv
import os
from weather import buscar_clima
from currency import buscar_cotacao
from database import criar_tabela, criar_usuario, buscar_usuario, salvar_cidade, ativar_diario, desativar_diario, buscar_usuarios_diario
from datetime import time
from zoneinfo import ZoneInfo

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
ESPERANDO_CIDADE = 1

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
Primeiro, defina sua cidade.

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
    if usuario[1] is None:
        await update.message.reply_text(
            "⚠️ Você não tem cidade salva.\n"
            "Digite a cidade que você quer receber informações sobre:"
        )
    return ESPERANDO_CIDADE

async def receber_cidade(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cidade = update.message.text
    user_id = update.effective_user.id

    dados = buscar_clima(cidade)

    if dados is None:
        await update.message.reply_text(
            "❌ Não encontrei essa cidade. Tente novamente."
        )
        return ESPERANDO_CIDADE

    salvar_cidade(user_id, dados["nome"])

    await update.message.reply_text(
        f"✅ Cidade definida como {dados['nome']}!"
    )

    return ConversationHandler.END

async def clima(update, context):
    user_id = update.effective_user.id
    usuario = buscar_usuario(user_id)
    cidade = usuario[1]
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
    user_id = update.effective_user.id
    usuario = buscar_usuario(user_id)
    cidade = usuario[1]
    dados1 = buscar_clima(cidade)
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

async def local(update, context):
    mensagem = """
Digite um novo local para receber informações sobre:
Envie /cancelar para cancelar"""
    await update.message.reply_text(mensagem)
    return ESPERANDO_CIDADE

async def diario(update, context):
    user_id = update.effective_user.id
    usuario = buscar_usuario(user_id)
    if usuario[2] == 0:
        mensagem = """
📅 Resumo diário

Status: ❌ Desativado

Para ativar, use:
/ativar"""
    elif usuario[2] == 1:
        mensagem = """
📅 Resumo diário

Status: ✅ Ativo

Para desativar, use:
/desativar"""
    await update.message.reply_text(mensagem)

async def ativar(update, context):
    user_id = update.effective_user.id

    ativar_diario(user_id)

    await update.message.reply_text(
        "✅ Resumo diário ativo!\n"
        "Você receberá seu resumo todos os dias às 08:00."
    )

async def desativar(update, context):
    user_id = update.effective_user.id

    desativar_diario(user_id)

    await update.message.reply_text(
        "❌ Resumo diário desativado."
    )

async def enviar_diario(context):
    usuarios = buscar_usuarios_diario()

    for usuario in usuarios:
        user_id = usuario[0]
        cidade = usuario[1]

        clima = buscar_clima(cidade)
        cotacao = buscar_cotacao()

        mensagem = f"""
🌅 BOM DIA!

🌤️ CLIMA — {clima["nome"]}

🌡️ {clima["temperatura"]}°C
☁️ {clima["condicao"]}
💧 Umidade: {clima["umidade"]}%
🌧️ Chuva: {clima["chance_chuva"]}%

━━━━━━━━━━━━━━

💰 COTAÇÕES

🇺🇸 USD → R$ {cotacao["dolar"]}
🇪🇺 EUR → R$ {cotacao["euro"]}
"""

        await context.bot.send_message(
            chat_id=user_id,
            text=mensagem
        )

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

/ativar
Ativa seu resumo diário.

/desativar
Desativa seu resumo diário.

/ajuda
Mostra esta mensagem.
"""
    
    await update.message.reply_text(mensagem)

async def cancelar(update, context):
    await update.message.reply_text("❌ Alteração de local cancelada.")
    return ConversationHandler.END

app = Application.builder().token(TOKEN).build()

conversa = ConversationHandler(
    entry_points=[
        CommandHandler("start", start),
        CommandHandler("local", local)
    ],

    states={
        ESPERANDO_CIDADE: [
            MessageHandler(
                filters.TEXT & ~filters.COMMAND,
                receber_cidade
            )
        ]
    },

    fallbacks=[CommandHandler("cancelar", cancelar)]
)
app.add_handler(conversa)
app.add_handler(CommandHandler("clima", clima))
app.add_handler(CommandHandler("cotacao", cotacao))
app.add_handler(CommandHandler("hoje", hoje))
app.add_handler(CommandHandler("local", local))
app.add_handler(CommandHandler("diario", diario))
app.add_handler(CommandHandler("ativar", ativar))
app.add_handler(CommandHandler("desativar", desativar))
app.add_handler(CommandHandler("ajuda", ajuda))

app.job_queue.run_daily(
    enviar_diario,
    time(hour=8, minute=0, tzinfo=ZoneInfo("America/Sao_Paulo"))
)

criar_tabela()
app.run_polling()
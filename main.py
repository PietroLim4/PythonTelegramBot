from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, ConversationHandler, MessageHandler, filters
from dotenv import load_dotenv
import os
from weather import buscar_clima
from currency import buscar_cotacao
from database import criar_tabela, criar_usuario, buscar_usuario, salvar_cidade, ativar_diario, desativar_diario, buscar_usuarios_diario, salvar_horario
from datetime import datetime
from zoneinfo import ZoneInfo

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
ESPERANDO_CIDADE = 1
ESPERANDO_HORARIO = 2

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
Defina sua cidade quando o bot solicitar.
Depois, use os comandos abaixo para consultar suas informações.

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

    if usuario is None or usuario[1] is None:
        await update.message.reply_text(
            "⚠️ Você ainda não tem uma cidade definida.\n"
            "Use /local para definir uma."
        )
        return
    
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

    if usuario is None or usuario[1] is None:
        await update.message.reply_text(
            "⚠️ Você ainda não tem uma cidade definida.\n"
            "Use /local para definir uma."
        )
        return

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
    horario = usuario[3]
    if usuario[2] == 0:
        mensagem = """
📅 Resumo diário

Status: ❌ Desativado

Para ativar, use:
/ativar"""
    elif usuario[2] == 1:
        mensagem = f"""
📅 Resumo diário

Status: ✅ Ativo
Horário: {horario}

Para desativar, use:
/desativar

Para alterar o horário, use:
/horario
"""
    await update.message.reply_text(mensagem)

async def ativar(update, context):
    user_id = update.effective_user.id
    ativar_diario(user_id)
    usuario = buscar_usuario(user_id)
    horario = usuario[3]

    await update.message.reply_text(
        f"✅ Resumo diário ativo!\n"
        f"Você receberá seu resumo todos os dias às {horario}.\n"
        f"Para trocar o horário, use /horario."
    )

async def desativar(update, context):
    user_id = update.effective_user.id

    desativar_diario(user_id)

    await update.message.reply_text(
        "❌ Resumo diário desativado."
    )

async def horario(update, context):

    await update.message.reply_text(
        "⏰ Digite o horário que você deseja receber o resumo.\n\n"
        "Use o formato HH:MM.\n"
        "Exemplo: 07:30\n\n"
        "Envie /cancelar para cancelar."
    )

    return ESPERANDO_HORARIO

async def receber_horario(update, context):
    horario = update.message.text

    try:
        datetime.strptime(horario, "%H:%M")
    except ValueError:
        await update.message.reply_text(
            "❌ Horário inválido.\n"
            "Use o formato HH:MM.\n"
            "Exemplo: 07:30"
        )
        return ESPERANDO_HORARIO

    user_id = update.effective_user.id

    salvar_horario(user_id, horario)

    await update.message.reply_text(
        f"✅ Horário alterado!\n"
        f"Você receberá seu resumo diariamente às {horario}."
    )

    return ConversationHandler.END

async def enviar_diario(context):
    agora = datetime.now(ZoneInfo("America/Sao_Paulo"))
    horario_atual = agora.strftime("%H:%M")

    usuarios = buscar_usuarios_diario(horario_atual)

    if not usuarios:
        return

    cotacao = buscar_cotacao()

    for usuario in usuarios:
        user_id = usuario[0]
        cidade = usuario[1]

        clima = buscar_clima(cidade)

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

/horario
Altera o horário do resumo diário.

/cancelar
Cancela uma operação em andamento.

/ajuda
Mostra esta mensagem.
"""
    
    await update.message.reply_text(mensagem)

async def cancelar(update, context):
    await update.message.reply_text(
        "❌ Operação cancelada."
    )
    return ConversationHandler.END

app = Application.builder().token(TOKEN).build()

conversa = ConversationHandler(
    entry_points=[
        CommandHandler("start", start),
        CommandHandler("local", local),
        CommandHandler("horario", horario)
    ],
    states={
        ESPERANDO_CIDADE: [
            MessageHandler(
                filters.TEXT & ~filters.COMMAND,
                receber_cidade
            )
        ],

        ESPERANDO_HORARIO: [
            MessageHandler(
                filters.TEXT & ~filters.COMMAND,
                receber_horario
            )
        ]
    },
    fallbacks=[
        CommandHandler("cancelar", cancelar)
    ]
)
app.add_handler(conversa)
app.add_handler(CommandHandler("clima", clima))
app.add_handler(CommandHandler("cotacao", cotacao))
app.add_handler(CommandHandler("hoje", hoje))
app.add_handler(CommandHandler("diario", diario))
app.add_handler(CommandHandler("ativar", ativar))
app.add_handler(CommandHandler("desativar", desativar))
app.add_handler(CommandHandler("ajuda", ajuda))
app.job_queue.run_repeating(
    enviar_diario,
    interval=60,
    first=0
)

criar_tabela()
app.run_polling()
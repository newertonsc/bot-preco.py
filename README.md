# 🤖 Bot de Preços em Python

Este bot monitora o preço de um produto (Amazon, Mercado Livre, etc.) e envia
um alerta no Telegram quando o valor cai abaixo do preço desejado.

## 🚀 Como usar

1. Crie um bot no Telegram com o [@BotFather](https://t.me/BotFather) e copie o TOKEN.
2. Descubra seu CHAT_ID com [@userinfobot](https://t.me/useridinfobot).
3. Configure as variáveis de ambiente no Railway:
   - URL_PRODUTO → link do produto
   - PRECO_DESEJADO → valor alvo (ex: 2500.00)
   - TELEGRAM_TOKEN → token do BotFather
   - CHAT_ID → seu ID do Telegram
4. Faça deploy no [Railway](https://railway.app).

O bot verificará o preço a cada 1h e enviará uma mensagem no Telegram quando o produto atingir o valor definido.

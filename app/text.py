TEXT_START = """💲 @SecuredCoinBot 💲

<i>Your trusted partner for secure transactions on Telegram.</i>

<b>🌟 Features:</b>
<i>Automated, Secure & Convenient</i>

<b>💰 Fees:</b>
• 3% <b>for transactions over</b> $100
• $3 <b>for transactions under</b> $100

<b>📊 Stats:</b>
• <i>Deals completed:</i> 26153
• <i>Disputes resolved:</i> 364

<b>💡 Usage:</b>
Buyer types /buyer (your address)
Seller types /seller (your address)

<i>Type / to see a list of all available commands</i>"""

CMD_SELLER_BAD = "❌ <b>Usage:</b> /seller (wallet_address)"
CMD_BALANCE = "❌ Unknown command. Please use /start to begin or refer to the command list"
CMD_PAY_SELLER = """<b>💼 Escrow Balance Check</b>

⚠️ There is currently <b>no balance</b> available on the {0}.

Please ensure funds have been deposited before attempting to pay the seller."""
CMD_COMMANDS = "❌ Unknown command. Please use /start to begin or refer to the command list."
CMD_REFUND_PAYMENT = "❌ Unknown command. Please use /start to begin or refer to the command list."
CMD_REFUND_BUYER = """<b>💼 Escrow Balance Check</b>

⚠️ There is currently <b>no balance</b> available on the {0}.

Please ensure funds have been deposited before attempting to refund the buyer."""

CMD_SELLER_SUCCESS_BAD = "❌ Usage: /seller (wallet_address)"

CMD_SELLER_SUCCESS = """<b>📍ESCROW ROLE DECLARATION</b>

⚡ SELLER @{0}
⚡ Userid: [{1}]

✅ BUYER WALLET
{2}"""
CMD_SELLER_SUCCESS_PLUS = """<b>💬 Buyer, go ahead and write</b> /buyer [ADDRESS]

<b>💡 Replace</b> [ADDRESS] with refund <b>wallet</b>"""

CMD_BUYER_SUCCESS = "❌ Usage: /buyer (wallet_address)"

CMD_BUYER_SUCCESS_PLUS = """<b>📍ESCROW ROLE DECLARATION</b>

⚡ BUYER @{0}
⚡ Userid: [{1}]

✅ BUYER WALLET
{2}"""

CMD_BUYER_SUCCESS_MORE = """<b>📍 TRANSACTION INFORMATION</b>

<b>⚡ SELLER</b>
💼 @{0}
<b>⚡ User ID: [{1}]</b>

<b>⚡ BUYER</b>
🛒 @{4}
⚡ User ID: [{5}]

<b>📝 TRANSACTION ID</b>
🟢 TX-{2}

<b>🟢 ESCROW ADDRESS</b>
{3} [USDT Trc20]

For vendors: Confirm the balance on live.blockcypher.com.

<b>Useful commands:</b>
🗒   /pay_seller = Always pays the seller.
🗒   /refund_buyer = Always refunds the buyer.

<b>⚠️ Remember:</b> /pay_seller won't refund your money if you're the buyer, regardless of what anyone says."""

CMD_RESET = """<b>⚠️ No active trade session found to reset.</b>

Start a new session by declaring the roles using 
 /buyer [address] or /seller [address]"""

CMD_SETCODEWORD = "❌ Unknown command. Please use /start to begin or refer to the command list."

CMD_VERIFY = "❌ Unknown command. Please use /start to begin or refer to the command list."

CMD_MYSTATS = "❌ Unknown command. Please use /start to begin or refer to the command list."

CMD_DISPUTE = "❌ Unknown command. Please use /start to begin or refer to the command list."
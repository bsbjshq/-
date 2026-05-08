import asyncio
        await asyncio.sleep(300)

        conn = sqlite3.connect(DB)
        c = conn.cursor()

        c.execute(
            "SELECT chat_id,wallet,remark FROM wallets"
        )

        wallets = c.fetchall()

        c.execute(
            "SELECT title,url FROM ads"
        )

        ads = c.fetchall()

        conn.close()

        for chat_id, wallet, remark in wallets:

            amount = 58200.38

            value = (
                "{:.2f}"
                .format(amount)
                .replace(".", "点")
            )

            if amount >= 100000:
                title = "🐋 鲸鱼资金预警"

            elif amount >= 10000:
                title = "🚨 大额资金异动"

            elif amount % 1 != 0:
                title = "⚠️ 注意核对金额"

            else:
                title = "💰 USDT到账提醒"

            text = (
                f"{title}\n\n"
                f"👤 钱包备注：{remark}\n\n"
                f"💵 金额：{value} USDT\n"
                f"📈 类型：收入\n\n"
                f"👛 地址：\n{wallet}"
            )

            buttons = []

            for ad_title, ad_url in ads:
                buttons.append([
                    InlineKeyboardButton(
                        text=ad_title,
                        url=ad_url
                    )
                ])

            markup = InlineKeyboardMarkup(
                inline_keyboard=buttons
            ) if buttons else None

            try:
                await bot.send_message(
                    chat_id,
                    text,
                    reply_markup=markup
                )
            except:
                pass


# =========================
# MAIN
# =========================

async def main():

    asyncio.create_task(fake_monitor())

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
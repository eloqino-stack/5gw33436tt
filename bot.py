# -*- coding: utf-8 -*-
import re
import html
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

BOT_TOKEN = "9028414003:AAF8K3UY6FE2xHYO69Js1bNvqkq4xBBcsGs"

# ============================================================
#  БАЗА ДАННЫХ (встроена)
# ============================================================
DB = {
    "usernames": {
        "grenochka44": {
            "telegram_id": "8667183795",
            "username": "@GRENOCHKA44",
            "display_name": "KOSTOCHKA44",
            "activity": "≈ апрель 2026 · 7 мес",
            "phone": "+7 999 066-56-96",
            "history": [
                {"date": "23.08.2026 21:00", "username": "@grenochka44", "name": "без имени"},
                {"date": "14.03.2026 00:25", "username": "@GRENOCHKA44", "name": "KOSTOCHKA44"},
            ],
            "groups_count": 47,
            "last_group_date": "04.11.2026",
            "interests_top": "Знакомства",
            "interests": [
                {"category": "Знакомства", "detail": "18+, поиск девушки/парня, знакомства и общение", "activity": "увлеченно, ~полгода"},
                {"category": "Сообщества", "detail": "Взаимные подписки, общение", "activity": "увлеченно, >года"},
                {"category": "Торговля", "detail": "Купля-продажа, подарки, цифровые подарки", "activity": "частенько, несколько месяцев"},
                {"category": "Бизнес", "detail": "Взаимный пиар, реферальные программы", "activity": "регулярно, ~неделю"},
                {"category": "Общение", "detail": "Знакомства, чат", "activity": "регулярно, ~месяц"},
                {"category": "18+", "detail": "Вирт", "activity": "~неделю"},
                {"category": "Криптовалюта", "detail": "NFT", "activity": "~неделю"},
                {"category": "Развлечения", "detail": "Троллинг", "activity": "~неделю"},
                {"category": "Секс", "detail": "Виртуальный секс", "activity": "~неделю"},
            ],
            "groups_sample": [
                {"date": "04.11.2026", "name": "Ищу Друга Подругу ❤️🔥 Знакомства", "username": "@md_chats"},
                {"date": "04.11.2026", "name": "Ищу парня / девушку / Любовь", "username": "@libimyCZ2"},
                {"date": "16.10.2026", "name": "💋 ищу девушку парня вз подписка Пиар чат", "username": "@premium_chat_vz"},
                {"date": "16.10.2026", "name": "🅂🄾🅅🄰 🄽🄴 🅂🄿🄸🅃", "username": "@moneta120"},
                {"date": "16.10.2026", "name": "Общалка 🖤 Ищу Девушку Друга Парня Подругу", "username": "@gruppa_obshcheniyaa"},
                {"date": "20.09.2026", "name": "Ищу девушку 👑 ВЗ ПОДПИСКА", "username": "@dndjdhdhj"},
                {"date": "11.09.2026", "name": "Вирт чат | Знакомства | Пошлый чат", "username": "@virtchat5643"},
                {"date": "15.08.2026", "name": "Продажа Покупка Подарков", "username": "@nft_chatks"},
            ],
        }
    },
    "phones": {
        "79990665696": {
            "fio": "Смирнов Константин Сергеевич",
            "birth": "11.12.2008",
            "age_note": "17 лет (на момент отчёта)",
            "phone": "+7 999 066-56-96",
            "region": "Санкт-Петербург, Ленинградская область",
            "operator": "МегаФон",
            "emails": ["kostay2255@gmail.com", "smirnovks2000@gmail.com"],
            "profiles": [
                {"service": "ВКонтакте", "data": "Костя Смирнов 11.12.2005, id 869134715"},
                {"service": "Госуслуги", "data": "учётная запись подтверждена и активна"},
                {"service": "MAX", "data": "Костя, id 234677888"},
                {"service": "Telegram", "data": "Grenochkischesnochkom, id 7621966690"},
                {"service": "Telegram", "data": "Grenochka44, id 8667183795"},
                {"service": "WhatsApp", "data": "+79990665696"},
            ],
            "work": [
                {"source": "JCat", "data": "Смирнов Константин, +79990665696"},
                {"source": "dodopizza.ru", "data": "кассир, СПб, пр. Богатырский 54/32, обновлено 13.08.2025"},
                {"source": "Avito / Пицца Плюс", "data": "помощник повара, СПб, ул. Наличная 22, обновлено 07.06.2026, статус: не согласован"},
            ],
            "banks": [
                {"bank": "ВТБ", "data": "С. Константин Сергеевич, 20.11.2026"},
                {"bank": "Озон Счёт Еком Банк", "data": "С. Константин Сергеевич, 20.11.2026"},
            ],
            "addresses": [
                {"type": "Актуальный", "addr": "г. Санкт-Петербург, пр-кт Богатырский, д. 54/32", "year": 2026},
                {"type": "Указан в базах", "addr": "г. Санкт-Петербург, ул. Наличная, д. 22", "year": 2026},
                {"type": "Место события (такси)", "addr": "Хабаровск, д. 85 / д. 41", "year": 2025},
            ],
            "registrations": ["carrotquest.io", "dodopizza.ru", "gosuslugi.ru", "jcat.ru", "max.ru", "maximumtest.ru", "ozon.ru", "taximaxim.ru", "telegram.org", "vk.com", "vtb.ru", "whatsapp.com"],
            "family": [
                {"relation": "Мать (вероятно)", "fio": "Смирнова Наталья Сергеевна", "birth": "05.10.1988", "phone": "+7 999 004-63-38"},
                {"relation": "Отец (вероятно)", "fio": "Смирнов Сергей Владимирович", "birth": "11.02.1983", "phone": None},
                {"relation": "Сестра (родственник)", "fio": "Смирнова Эвелина Сергеевна", "birth": "14.02.2019", "phone": None},
            ],
        },
        "79990046338": {
            "fio": "Смирнова Наталья Сергеевна",
            "birth": "05.10.1988",
            "age_note": "38 лет (на момент отчёта)",
            "phone": "+7 999 004-63-38",
            "passport": "4708184697 (активный, выдан 21.10.2008)",
            "snils": "13550757660",
            "passport_issued_by": "ТП в гор. Снежногорске МО УФМС России по Мурманской обл. в гор. Североморске",
            "registration_address": "Мурманская обл., г. Снежногорск, ул. Октябрьская, д. 28, кв. 45",
            "actual_address": "г. Санкт-Петербург, пр-кт Комендантский, д. 59, корп. 1, кв. 225",
            "profiles": [
                {"service": "ВКонтакте", "data": "Борис Николаев 02.03.1999, id 535503534 (возможный)"},
                {"service": "Госуслуги", "data": "учётная запись подтверждена и активна"},
                {"service": "MAX", "data": "Наталья, id 13614300"},
                {"service": "Telegram", "data": "Smirnovans2, id 908676834"},
            ],
            "banks": [
                {"bank": "Озон Счёт Еком Банк", "data": "С. Наталья Сергеевна, 18.12.2025"},
                {"bank": "Сбербанк", "data": "С. Наталья Сергеевна, 18.12.2025"},
            ],
            "registrations": ["gosuslugi.ru", "kibil.ru", "max.ru", "maximumtest.ru", "ozon.ru", "sberbank.ru", "telegram.org", "vk.com"],
            "family": [
                {"relation": "Сын (вероятно)", "fio": "Смирнов Константин Сергеевич", "birth": "11.12.2008", "phone": "+7 999 066-56-96"},
                {"relation": "Муж (вероятно)", "fio": "Смирнов Сергей Владимирович", "birth": "11.02.1983", "phone": None},
                {"relation": "Дочь (родственник)", "fio": "Смирнова Эвелина Сергеевна", "birth": "14.02.2019", "phone": None},
            ],
        },
    },
}

# ============================================================
#  БОТ
# ============================================================
bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()


def esc(s):
    return html.escape(str(s)) if s is not None else "—"


def normalize_username(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^https?://t\.me/", "", text, flags=re.I)
    text = text.lstrip("@")
    return text.lower()


def normalize_phone(text: str) -> str:
    digits = re.sub(r"\D", "", text)
    if len(digits) == 10 and digits.startswith("9"):
        digits = "7" + digits
    if len(digits) == 11 and digits.startswith("8"):
        digits = "7" + digits[1:]
    return digits


def render_username(key: str):
    u = DB["usernames"].get(key)
    if not u:
        return None
    L = []
    L.append("👤 <b>ПРОФИЛЬ TELEGRAM</b>")
    L.append("━━━━━━━━━━━━━━━━━━━━")
    L.append(f"🔗 <b>Username:</b> {esc(u['username'])}")
    L.append(f"🪪 <b>Отображаемое имя:</b> {esc(u['display_name'])}")
    L.append(f"🆔 <b>Telegram ID:</b> <code>{esc(u['telegram_id'])}</code>")
    if u.get("activity"):
        L.append(f"📅 <b>Активность:</b> {esc(u['activity'])}")
    if u.get("phone"):
        L.append("")
        L.append("📱 <b>ТЕЛЕФОН</b>")
        L.append(f"   <code>{esc(u['phone'])}</code>")
    if u.get("history"):
        L.append("")
        L.append("🕓 <b>ИСТОРИЯ НИКОВ</b>")
        for h in u["history"]:
            L.append(f"   • {esc(h['date'])} — {esc(h['username'])} → {esc(h['name'])}")
    if u.get("interests"):
        L.append("")
        L.append("🎯 <b>ИНТЕРЕСЫ</b>")
        if u.get("interests_top"):
            L.append(f"   <i>Сильнее всего: {esc(u['interests_top'])}</i>")
        for i in u["interests"]:
            L.append(f"   • <b>{esc(i['category'])}</b> — {esc(i['detail'])}")
            L.append(f"     <i>{esc(i['activity'])}</i>")
    if u.get("groups_sample"):
        L.append("")
        L.append(f"👥 <b>ГРУППЫ</b> (всего: {u.get('groups_count', len(u['groups_sample']))})")
        L.append(f"   Последняя активность: {esc(u.get('last_group_date', '—'))}")
        L.append("")
        for g in u["groups_sample"]:
            L.append(f"   ▫️ {esc(g['date'])} — {esc(g['name'])}")
            L.append(f"      {esc(g['username'])}")
    L.append("")
    L.append("━━━━━━━━━━━━━━━━━━━━")
    return "\n".join(L)


def render_phone(key: str):
    p = DB["phones"].get(key)
    if not p:
        return None
    L = []
    L.append("📱 <b>ПРОФИЛЬ ПО НОМЕРУ</b>")
    L.append("━━━━━━━━━━━━━━━━━━━━")
    L.append(f"👤 <b>ФИО:</b> {esc(p['fio'])}")
    L.append(f"🎂 <b>Дата рождения:</b> {esc(p['birth'])}")
    if p.get("age_note"):
        L.append(f"   <i>{esc(p['age_note'])}</i>")
    L.append(f"📞 <b>Телефон:</b> <code>{esc(p['phone'])}</code>")
    if p.get("region") or p.get("operator"):
        L.append("")
        L.append("📡 <b>ОПЕРАТОР / РЕГИОН</b>")
        if p.get("operator"):
            L.append(f"   • Оператор: {esc(p['operator'])}")
        if p.get("region"):
            L.append(f"   • Регион: {esc(p['region'])}")
    if p.get("emails"):
        L.append("")
        L.append("📧 <b>EMAIL</b>")
        for e in p["emails"]:
            L.append(f"   • {esc(e)}")
    if p.get("passport") or p.get("snils"):
        L.append("")
        L.append("📄 <b>ДОКУМЕНТЫ</b>")
        if p.get("passport"):
            L.append(f"   • Паспорт: <code>{esc(p['passport'])}</code>")
        if p.get("snils"):
            L.append(f"   • СНИЛС: <code>{esc(p['snils'])}</code>")
        if p.get("passport_issued_by"):
            L.append(f"   • Кем выдан: {esc(p['passport_issued_by'])}")
    if p.get("registration_address") or p.get("actual_address"):
        L.append("")
        L.append("🏠 <b>АДРЕСА</b>")
        if p.get("registration_address"):
            L.append(f"   • Регистрация: {esc(p['registration_address'])}")
        if p.get("actual_address"):
            L.append(f"   • Проживание: {esc(p['actual_address'])}")
    if p.get("profiles"):
        L.append("")
        L.append("🌐 <b>ПРОФИЛИ</b>")
        for pr in p["profiles"]:
            L.append(f"   • <b>{esc(pr['service'])}</b>: {esc(pr['data'])}")
    if p.get("work"):
        L.append("")
        L.append("💼 <b>РАБОТА</b>")
        for w in p["work"]:
            L.append(f"   • <b>{esc(w['source'])}</b>: {esc(w['data'])}")
    if p.get("banks"):
        L.append("")
        L.append("🏦 <b>БАНКИ</b>")
        for b in p["banks"]:
            L.append(f"   • <b>{esc(b['bank'])}</b>: {esc(b['data'])}")
    if p.get("addresses"):
        L.append("")
        L.append("📍 <b>АДРЕСА (детально)</b>")
        for a in p["addresses"]:
            L.append(f"   • <b>{esc(a['type'])}</b> ({esc(a['year'])}): {esc(a['addr'])}")
    if p.get("registrations"):
        L.append("")
        L.append("🔐 <b>РЕГИСТРАЦИИ НА САЙТАХ</b>")
        L.append("   " + ", ".join(esc(r) for r in p["registrations"]))
    if p.get("family"):
        L.append("")
        L.append("👨‍👩‍👧 <b>СЕМЬЯ / СВЯЗИ</b>")
        for f in p["family"]:
            L.append(f"   • <b>{esc(f['relation'])}</b>")
            L.append(f"     {esc(f['fio'])} ({esc(f['birth'])})")
            if f.get("phone"):
                L.append(f"     📞 <code>{esc(f['phone'])}</code>")
    L.append("")
    L.append("━━━━━━━━━━━━━━━━━━━━")
    return "\n".join(L)


def chunk_text(text: str, limit: int = 4000):
    """Режет длинный текст по строкам, чтобы не упереться в лимит 4096."""
    if len(text) <= limit:
        return [text]
    parts, cur = [], ""
    for line in text.split("\n"):
        if len(cur) + len(line) + 1 > limit:
            parts.append(cur)
            cur = line
        else:
            cur += ("\n" if cur else "") + line
    if cur:
        parts.append(cur)
    return parts


async def send_long(message: Message, text: str):
    for part in chunk_text(text):
        await message.answer(part)


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "👋 <b>Привет!</b>\n\n"
        "Ищу информацию двумя способами:\n\n"
        "🔗 <b>По нику</b> — отправь <code>@username</code>\n"
        "📱 <b>По номеру</b> — отправь <code>+7XXXXXXXXXX</code>\n\n"
        "Просто напиши ник или номер."
    )


@dp.message(F.text)
async def handle_text(message: Message):
    text = message.text.strip()

    # телефон
    digits = re.sub(r"\D", "", text)
    if len(digits) >= 10:
        key = normalize_phone(text)
        result = render_phone(key)
        if result:
            await send_long(message, result)
        else:
            await message.answer("❌ По этому номеру ничего не найдено.")
        return

    # ник
    if text.startswith("@") or text.lower().startswith("t.me/") or re.fullmatch(r"[A-Za-z0-9_]{4,32}", text):
        key = normalize_username(text)
        result = render_username(key)
        if result:
            await send_long(message, result)
        else:
            await message.answer("❌ По этому нику ничего не найдено.")
        return

    await message.answer(
        "🤔 Не понял запрос.\n"
        "Отправь <code>@username</code> или номер <code>+7XXXXXXXXXX</code>."
    )


async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN .env faylida topilmadi!")

bot = Bot(token=TOKEN)
dp = Dispatcher()

quiz_states = {}

# TEST SAVOLLARI

quiz_questions = {
    "easy": [
        {"question": "A harfi bilan boshlanadigan so'zni toping.", "options": ["Apple", "Dog", "Red"], "correct": 0},
        {"question": "Apple so'zining tarjimasi nima?", "options": ["Olma", "Banan", "Uzum"], "correct": 0},
        {"question": "Cat qanday hayvon?", "options": ["It", "Mushuk", "Sher"], "correct": 1},
        {"question": "Red qaysi rang?", "options": ["Ko'k", "Yashil", "Qizil"], "correct": 2},
        {"question": "Dog so'zining tarjimasi nima?", "options": ["It", "Mushuk", "Quyon"], "correct": 0},
        {"question": "Five nechchi?", "options": ["3", "5", "7"], "correct": 1},
        {"question": "Lion qanday hayvon?", "options": ["Fil", "Sher", "Maymun"], "correct": 1},
        {"question": "Blue qaysi rang?", "options": ["Sariq", "Qizil", "Ko'k"], "correct": 2},
        {"question": "Elephant so'zining tarjimasi nima?", "options": ["Fil", "Yo'lbars", "Ayiq"], "correct": 0},
        {"question": "Ten nechchi?", "options": ["8", "9", "10"], "correct": 2},
    ],

    "medium": [
        {"question": "B harfi bilan boshlanadigan so'zni toping.", "options": ["Cat", "Ball", "Dog"], "correct": 1},
        {"question": "Twelve nechchi?", "options": ["10", "11", "12"], "correct": 2},
        {"question": "Rabbit so'zining tarjimasi nima?", "options": ["Quyon", "Tulki", "Ayiq"], "correct": 0},
        {"question": "Green qaysi rang?", "options": ["Yashil", "Kulrang", "Oq"], "correct": 0},
        {"question": "G harfi bilan boshlanadigan hayvon qaysi?", "options": ["Tiger", "Giraffe", "Lion"], "correct": 1},
        {"question": "Twenty nechchi?", "options": ["12", "20", "30"], "correct": 1},
        {"question": "Duck so'zining tarjimasi nima?", "options": ["Qush", "O'rdak", "Baliq"], "correct": 1},
        {"question": "Purple qaysi rang?", "options": ["Pushti", "Binafsha", "Jigarrang"], "correct": 1},
        {"question": "Z harfi bilan boshlanadigan hayvonni toping.", "options": ["Zebra", "Rabbit", "Monkey"], "correct": 0},
        {"question": "Fourteen nechchi?", "options": ["14", "15", "16"], "correct": 0},
    ],

    "hard": [
        {"question": "X harfi bilan boshlanadigan so'zni toping.", "options": ["Xylophone", "Yellow", "Water"], "correct": 0},
        {"question": "Twenty-five nechchi?", "options": ["15", "25", "30"], "correct": 1},
        {"question": "Butterfly so'zining tarjimasi nima?", "options": ["Asalari", "Chumoli", "Kapalak"], "correct": 2},
        {"question": "Kulrang ingliz tilida qanday aytiladi?", "options": ["Brown", "Gray", "Gold"], "correct": 1},
        {"question": "Crocodile qaysi hayvon?", "options": ["Timsoh", "Karkidon", "Begemot"], "correct": 0},
        {"question": "Thirty nechchi?", "options": ["13", "20", "30"], "correct": 2},
        {"question": "Oqqush ingliz tilida nima?", "options": ["Swan", "Eagle", "Owl"], "correct": 0},
        {"question": "Oltin rang ingliz tilida qanday aytiladi?", "options": ["White", "Gold", "Black"], "correct": 1},
        {"question": "Dolphin qaysi hayvon?", "options": ["Akula", "Kit", "Delfin"], "correct": 2},
        {"question": "26 sonining inglizcha yozilishi qaysi?", "options": ["Twenty-six", "Twenty-nine", "Thirty-six"], "correct": 0},
    ],
}

LEVEL_NAMES = {
    "easy": "🟢 Oson",
    "medium": "🟡 O'rta",
    "hard": "🔴 Qiyin",
}


# TUGMALAR

def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔤 Alifboni o'rganish", callback_data="alphabet")],
        [InlineKeyboardButton(text="🔢 Sonlarni o'rganish", callback_data="numbers")],
        [InlineKeyboardButton(text="🐶 Hayvonlar", callback_data="animals")],
        [InlineKeyboardButton(text="🎨 Ranglar", callback_data="colors")],
        [InlineKeyboardButton(text="🧩 Test o'yinlari", callback_data="games")],
    ])


def back_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🏠 Bosh menyu", callback_data="main_menu")]
    ])


def level_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🟢 Oson daraja", callback_data="level:easy")],
        [InlineKeyboardButton(text="🟡 O'rta daraja", callback_data="level:medium")],
        [InlineKeyboardButton(text="🔴 Qiyin daraja", callback_data="level:hard")],
        [InlineKeyboardButton(text="🏠 Bosh menyu", callback_data="main_menu")],
    ])


# START

@dp.callback_query(F.data == "main_menu")
async def show_main_menu(callback: CallbackQuery):
    quiz_states.pop(callback.from_user.id, None)

    await callback.message.answer(
        "🏠 BOSH MENYU\n\nQaysi darsni boshlaymiz? 😊",
        reply_markup=main_menu(),
    )

    await callback.answer()


@dp.message(CommandStart())
async def start(message: Message):
    quiz_states.pop(message.from_user.id, None)

    await message.answer(
        "🌈 Assalomu alaykum!\n\n"
        "Welcome to Kids English! 🎓\n\n"
        "Bu yerda ingliz tilini o'yin orqali o'rganamiz.\n\n"
        "🇬🇧 Ingliz tilini 0 dan o'rganamiz!\n"
        "🔤 Alifbo, 🔢 sonlar, 🐶 hayvonlar va 🎨 ranglar.\n"
        "🧩 Oson, o'rta va qiyin darajadagi testlar!\n\n"
        "Qaysi darsni boshlaymiz? 😊",
        reply_markup=main_menu(),
    )


# ALIFBO A-Z

@dp.callback_query(F.data == "alphabet")
async def alphabet(callback: CallbackQuery):

    alphabet_list = [
        ("A a", "Ey", "Apple", "Olma", "🍎"),
        ("B b", "Bi", "Ball", "To'p", "⚽"),
        ("C c", "Si", "Cat", "Mushuk", "🐱"),
        ("D d", "Di", "Dog", "It", "🐶"),
        ("E e", "I", "Elephant", "Fil", "🐘"),
        ("F f", "Ef", "Fish", "Baliq", "🐟"),
        ("G g", "Ji", "Giraffe", "Jirafa", "🦒"),
        ("H h", "Eych", "House", "Uy", "🏠"),
        ("I i", "Ay", "Ice cream", "Muzqaymoq", "🍦"),
        ("J j", "Jey", "Juice", "Sharbat", "🧃"),
        ("K k", "Key", "Kite", "Varrak", "🪁"),
        ("L l", "El", "Lion", "Sher", "🦁"),
        ("M m", "Em", "Monkey", "Maymun", "🐵"),
        ("N n", "En", "Nose", "Burun", "👃"),
        ("O o", "Ou", "Orange", "Apelsin", "🍊"),
        ("P p", "Pi", "Panda", "Panda", "🐼"),
        ("Q q", "Kyu", "Queen", "Malika", "👑"),
        ("R r", "Ar", "Rabbit", "Quyon", "🐰"),
        ("S s", "Es", "Sun", "Quyosh", "☀️"),
        ("T t", "Ti", "Tiger", "Yo'lbars", "🐯"),
        ("U u", "Yu", "Umbrella", "Soyabon", "☂️"),
        ("V v", "Vi", "Van", "Furgon", "🚐"),
        ("W w", "Dablyu", "Water", "Suv", "💧"),
        ("X x", "Eks", "Xylophone", "Ksilofon", "🎵"),
        ("Y y", "Way", "Yellow", "Sariq", "🟡"),
        ("Z z", "Zed", "Zebra", "Zebra", "🦓"),
    ]

    await callback.answer("🔤 Alifbo darsi boshlandi!")

    text = "🔤 INGLIZ ALIFBOSI A-Z!\n\n"

    for index, (letter, pronunciation, word, uzbek, emoji) in enumerate(alphabet_list, 1):

        text += (
            f"{index}. {letter}\n"
            f"🔊 Harf o'qilishi: {pronunciation}\n"
            f"📖 {word} — {uzbek} {emoji}\n\n"
        )

        if index % 13 == 0:
            await callback.message.answer(text, reply_markup=back_menu())
            text = "🔤 ALIFBO DAVOMI!\n\n"

    if text != "🔤 ALIFBO DAVOMI!\n\n":
        text += "🎉 Barakalla! 26 ta harfni o'rgandik!"
        await callback.message.answer(text, reply_markup=back_menu())


# SONLAR 1-30

@dp.callback_query(F.data == "numbers")
async def numbers(callback: CallbackQuery):

    number_list = [
        (1, "One", "Van", "☝️"),
        (2, "Two", "Tu", "✌️"),
        (3, "Three", "Sri", "3️⃣"),
        (4, "Four", "For", "4️⃣"),
        (5, "Five", "Fayv", "5️⃣"),
        (6, "Six", "Siks", "6️⃣"),
        (7, "Seven", "Sevn", "7️⃣"),
        (8, "Eight", "Eyt", "8️⃣"),
        (9, "Nine", "Nayn", "9️⃣"),
        (10, "Ten", "Ten", "🔟"),
        (11, "Eleven", "Ileven", "🍭"),
        (12, "Twelve", "Tvelv", "🎁"),
        (13, "Thirteen", "Sertin", "🎈"),
        (14, "Fourteen", "Fortin", "🧸"),
        (15, "Fifteen", "Fiftin", "⭐"),
        (16, "Sixteen", "Sikstin", "🍬"),
        (17, "Seventeen", "Seventin", "🎀"),
        (18, "Eighteen", "Eytin", "🎂"),
        (19, "Nineteen", "Nayntin", "🦋"),
        (20, "Twenty", "Tuenti", "🚗"),
        (21, "Twenty-one", "Tuenti van", "🚂"),
        (22, "Twenty-two", "Tuenti tu", "🚕"),
        (23, "Twenty-three", "Tuenti sri", "⚽"),
        (24, "Twenty-four", "Tuenti for", "🎈"),
        (25, "Twenty-five", "Tuenti fayv", "🎁"),
        (26, "Twenty-six", "Tuenti siks", "🍎"),
        (27, "Twenty-seven", "Tuenti sevn", "🐱"),
        (28, "Twenty-eight", "Tuenti eyt", "🦋"),
        (29, "Twenty-nine", "Tuenti nayn", "🌟"),
        (30, "Thirty", "Serti", "🎂"),
    ]

    text = "🔢 SONLARNI O'RGANAMIZ!\n\n"

    for number, english, pronunciation, emoji in number_list:
        text += (
            f"{emoji} {number} — {english}\n"
            f"🔊 O'qilishi: {pronunciation}\n\n"
        )

    text += "🎉 Barakalla! 1 dan 30 gacha sonlarni o'rgandik!"

    await callback.message.answer(text, reply_markup=back_menu())
    await callback.answer()
    # HAYVONLAR - 60 TA

@dp.callback_query(F.data == "animals")
async def animals(callback: CallbackQuery):

    animal_list = [
        ("Cat", "Ket", "Mushuk", "🐱"),
        ("Dog", "Dog", "It", "🐶"),
        ("Lion", "Layon", "Sher", "🦁"),
        ("Elephant", "Elifent", "Fil", "🐘"),
        ("Tiger", "Tayger", "Yo'lbars", "🐯"),
        ("Monkey", "Manki", "Maymun", "🐵"),
        ("Rabbit", "Rebit", "Quyon", "🐰"),
        ("Bear", "Ber", "Ayiq", "🐻"),
        ("Fox", "Foks", "Tulki", "🦊"),
        ("Wolf", "Vulf", "Bo'ri", "🐺"),
        ("Horse", "Hors", "Ot", "🐴"),
        ("Cow", "Kau", "Sigir", "🐮"),
        ("Sheep", "Ship", "Qo'y", "🐑"),
        ("Goat", "Gout", "Echki", "🐐"),
        ("Chicken", "Chikin", "Tovuq", "🐔"),
        ("Duck", "Dak", "O'rdak", "🦆"),
        ("Fish", "Fish", "Baliq", "🐟"),
        ("Bird", "Berd", "Qush", "🐦"),
        ("Giraffe", "Jiraf", "Jirafa", "🦒"),
        ("Zebra", "Zebra", "Zebra", "🦓"),
        ("Snake", "Sneyk", "Ilon", "🐍"),
        ("Turtle", "Tertl", "Toshbaqa", "🐢"),
        ("Dolphin", "Dolfin", "Delfin", "🐬"),
        ("Panda", "Penda", "Panda", "🐼"),
        ("Kangaroo", "Kengaru", "Kenguru", "🦘"),
        ("Frog", "Frog", "Qurbaqa", "🐸"),
        ("Pig", "Pig", "Cho'chqa", "🐷"),
        ("Deer", "Dir", "Kiyik", "🦌"),
        ("Camel", "Kemel", "Tuya", "🐪"),
        ("Owl", "Aul", "Boyqush", "🦉"),
        ("Parrot", "Perrot", "To'tiqush", "🦜"),
        ("Peacock", "Pikok", "Tovus", "🦚"),
        ("Swan", "Svon", "Oqqush", "🦢"),
        ("Eagle", "Igl", "Burgut", "🦅"),
        ("Penguin", "Pengvin", "Pingvin", "🐧"),
        ("Bat", "Bet", "Ko'rshapalak", "🦇"),
        ("Whale", "Veyl", "Kit", "🐋"),
        ("Shark", "Shark", "Akula", "🦈"),
        ("Octopus", "Oktopus", "Sakkizoyoq", "🐙"),
        ("Crab", "Kreb", "Qisqichbaqa", "🦀"),
        ("Lobster", "Lobster", "Omar", "🦞"),
        ("Bee", "Bi", "Asalari", "🐝"),
        ("Butterfly", "Baterflay", "Kapalak", "🦋"),
        ("Ant", "Ent", "Chumoli", "🐜"),
        ("Spider", "Spayder", "O'rgimchak", "🕷️"),
        ("Snail", "Sneyl", "Shilliqqurt", "🐌"),
        ("Ladybug", "Leydibag", "Xonqizi", "🐞"),
        ("Crocodile", "Krokodayl", "Timsoh", "🐊"),
        ("Hippo", "Hipou", "Begemot", "🦛"),
        ("Rhino", "Rayno", "Karkidon", "🦏"),
        ("Squirrel", "Skvirrel", "Olmaxon", "🐿️"),
        ("Hamster", "Hemster", "Xomyak", "🐹"),
        ("Koala", "Kouala", "Koala", "🐨"),
        ("Raccoon", "Rakun", "Yenot", "🦝"),
        ("Leopard", "Lepard", "Qoplon", "🐆"),
        ("Cheetah", "Chita", "Gepard", "🐆"),
        ("Gorilla", "Gorilla", "Gorilla", "🦍"),
        ("Buffalo", "Bafalou", "Buyvol", "🐃"),
        ("Donkey", "Donki", "Eshak", "🫏"),
        ("Turkey", "Terki", "Kurka", "🦃"),
        ("Llama", "Lama", "Lama", "🦙"),
    ]

    await callback.answer("🐾 Hayvonlar darsi boshlandi!")

    text = "🐶 HAYVONLARNI O'RGANAMIZ!\n\n"

    for index, (english, pronunciation, uzbek, emoji) in enumerate(animal_list, 1):

        text += (
            f"{index}. {emoji} {english} — {uzbek}\n"
            f"🔊 O'qilishi: {pronunciation}\n\n"
        )

        if index % 15 == 0:
            await callback.message.answer(
                text,
                reply_markup=back_menu()
            )

            text = "🐾 HAYVONLAR DAVOMI!\n\n"

    if text != "🐾 HAYVONLAR DAVOMI!\n\n":
        text += "🎉 Barakalla! 60 ta hayvonni o'rgandik!"

        await callback.message.answer(
            text,
            reply_markup=back_menu()
        )


# RANGLAR - 12 TA

@dp.callback_query(F.data == "colors")
async def colors(callback: CallbackQuery):

    color_list = [
        ("Red", "Qizil", "🔴", "❤️ Qizil yurakcha", "🍎 Qizil olma"),
        ("Orange", "To'q sariq", "🟠", "📙 To'q sariq kitob", "🍊 Apelsin"),
        ("Yellow", "Sariq", "🟡", "💛 Sariq yurakcha", "🍌 Sariq banan"),
        ("Green", "Yashil", "🟢", "🍏 Yashil olma", "🍐 Yashil nok"),
        ("Blue", "Ko'k", "🔵", "👖 Ko'k shim", "🥶 Ko'k yuz"),
        ("Purple", "Binafsha", "🟣", "🟪 Binafsha to'rtburchak", "🍇 Uzum"),
        ("Pink", "Pushti", "👛", "👚 Pushti ko'ylak", "🌸 Pushti gul"),
        ("Black", "Qora", "⚫", "⬛ Qora to'rtburchak", "🎩 Qora shlyapa"),
        ("White", "Oq", "⚪", "🐻‍❄️ Oq ayiq", "🥥 Oq kokos"),
        ("Brown", "Jigarrang", "🟤", "🥾 Jigarrang etik", "🐻 Jigarrang ayiq"),
        ("Gray", "Kulrang", "🩶", "🌪 Kulrang bo'ron", "🐘 Kulrang fil"),
        ("Gold", "Oltin rang", "🟨", "👑 Oltin toj", "🍍 Ananas"),
    ]

    text = "🎨 RANGLARNI O'RGANAMIZ!\n\n"

    for english, uzbek, emoji, example1, example2 in color_list:

        text += (
            f"{emoji} {english} — {uzbek}\n"
            f"{example1}\n"
            f"{example2}\n\n"
        )

    text += "🎉 Barakalla! 12 ta rangni o'rgandik! 🌈"

    await callback.message.answer(
        text,
        reply_markup=back_menu()
    )

    await callback.answer()


# TEST SAVOLINI YUBORISH

async def send_quiz_question(message: Message, user_id: int):

    state = quiz_states[user_id]

    questions = quiz_questions[state["level"]]

    question_number = state["index"]

    question = questions[question_number]

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text=f"A) {question['options'][0]}",
                callback_data="quiz_answer:0"
            )
        ],
        [
            InlineKeyboardButton(
                text=f"B) {question['options'][1]}",
                callback_data="quiz_answer:1"
            )
        ],
        [
            InlineKeyboardButton(
                text=f"C) {question['options'][2]}",
                callback_data="quiz_answer:2"
            )
        ],
        [
            InlineKeyboardButton(
                text="🏠 Bosh menyu",
                callback_data="main_menu"
            )
        ],
    ])

    await message.answer(
        f"🧩 KIDS ENGLISH TESTI\n"
        f"📚 Daraja: {LEVEL_NAMES[state['level']]}\n\n"
        f"📌 Savol: {question_number + 1}/{len(questions)}\n"
        f"⭐ Ball: {state['score']}\n\n"
        f"{question['question']}\n\n"
        "Javobni tanlang:",
        reply_markup=keyboard
    )


# TEST BOSHLASH VA DARAJA TANLASH

@dp.callback_query(F.data == "games")
async def games(callback: CallbackQuery):

    quiz_states.pop(callback.from_user.id, None)

    await callback.message.answer(
        "🧩 TEST DARAJASINI TANLANG!\n\n"
        "🟢 Oson — boshlang'ich savollar\n"
        "🟡 O'rta — biroz murakkab savollar\n"
        "🔴 Qiyin — murakkabroq savollar\n\n"
        "Har bir darajada 10 tadan savol bor.",
        reply_markup=level_menu()
    )

    await callback.answer()
    # TESTNI BOSHLASH

@dp.callback_query(F.data.startswith("level:"))
async def start_level_quiz(callback: CallbackQuery):

    level = callback.data.split(":", 1)[1]

    if level not in quiz_questions:
        await callback.answer(
            "Daraja topilmadi!",
            show_alert=True
        )
        return

    user_id = callback.from_user.id

    quiz_states[user_id] = {
        "level": level,
        "index": 0,
        "score": 0,
        "answered": False,
    }

    await callback.answer("Test boshlandi!")

    await callback.message.answer(
        f"🌟 {LEVEL_NAMES[level]} daraja boshlandi!\n\n"
        "📚 Jami 10 ta savol.\n"
        "🔘 A, B yoki C javobini tanlang.\n"
        "⭐ Har bir to'g'ri javob uchun 1 ball!\n\n"
        "Omad tilaymiz! 🍀"
    )

    await send_quiz_question(callback.message, user_id)


# TEST JAVOBINI TEKSHIRISH

@dp.callback_query(F.data.startswith("quiz_answer:"))
async def check_quiz_answer(callback: CallbackQuery):

    user_id = callback.from_user.id

    if user_id not in quiz_states:
        await callback.answer(
            "Testni qaytadan boshlang!",
            show_alert=True
        )
        return

    state = quiz_states[user_id]

    if state["answered"]:
        await callback.answer("Bu savolga javob berdingiz!")
        return

    answer = int(callback.data.split(":")[1])

    questions = quiz_questions[state["level"]]

    question = questions[state["index"]]

    correct = question["correct"]

    if answer == correct:

        state["score"] += 1

        state["answered"] = True

        await callback.message.answer(
            "🎉 BARAKALLA!\n\n"
            "✅ To'g'ri javob!\n"
            f"⭐ Ballingiz: {state['score']}"
        )

        next_keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="➡️ Keyingi savol",
                    callback_data="quiz_next"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🏠 Bosh menyu",
                    callback_data="main_menu"
                )
            ],
        ])

        await callback.message.answer(
            "Keyingi savolga tayyormisiz? 😊",
            reply_markup=next_keyboard
        )

        await callback.answer()

    else:

        correct_option = question["options"][correct]

        await callback.message.answer(
            "❌ Bu javob to'g'ri emas.\n"
            f"💡 To'g'ri javob: {correct_option}\n\n"
            "😊 Yana bir bor urinib ko'ring!"
        )

        await callback.answer(
            "Yana urinib ko'ring!",
            show_alert=True
        )


# KEYINGI SAVOL VA TEST NATIJASI

@dp.callback_query(F.data == "quiz_next")
async def next_question(callback: CallbackQuery):

    user_id = callback.from_user.id

    if user_id not in quiz_states:
        await callback.answer(
            "Testni qaytadan boshlang!",
            show_alert=True
        )
        return

    state = quiz_states[user_id]

    if not state["answered"]:
        await callback.answer(
            "Avval savolga to'g'ri javob bering!",
            show_alert=True
        )
        return

    state["index"] += 1

    state["answered"] = False

    questions = quiz_questions[state["level"]]

    if state["index"] < len(questions):

        await callback.answer("Keyingi savol!")

        await send_quiz_question(
            callback.message,
            user_id
        )

        return

    score = state["score"]

    total = len(questions)

    if score == total:
        result = "🏆 AJOYIB! Barcha savollarga to'g'ri javob berdingiz!"

    elif score >= 7:
        result = "🌟 Juda yaxshi! Siz zo'r natija ko'rsatdingiz!"

    elif score >= 4:
        result = "👏 Yaxshi! Yana mashq qilsangiz, yanada zo'r bo'ladi!"

    else:
        result = "😊 Mashq qilishda davom eting! Siz albatta uddalaysiz!"

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🔄 Shu darajani qayta boshlash",
                callback_data=f"level:{state['level']}"
            )
        ],
        [
            InlineKeyboardButton(
                text="🎚 Boshqa darajani tanlash",
                callback_data="games"
            )
        ],
        [
            InlineKeyboardButton(
                text="🏠 Bosh menyu",
                callback_data="main_menu"
            )
        ],
    ])

    await callback.message.answer(
        "🎓 TEST YAKUNLANDI!\n\n"
        f"📚 Daraja: {LEVEL_NAMES[state['level']]}\n"
        f"⭐ Natijangiz: {score}/{total}\n\n"
        f"{result}\n\n"
        "🎉 Ishtirokingiz uchun rahmat!",
        reply_markup=keyboard
    )

    quiz_states.pop(user_id, None)

    await callback.answer("Test tugadi!")


# BOTNI ISHGA TUSHIRISH

async def main():

    print("Kids English bot ishga tushdi!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
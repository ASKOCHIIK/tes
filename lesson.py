import telebot #сторонний модлуль
from telebot import types
import random

bot = telebot.TeleBot('8369530901:AAFDUkt8fZgTK9pkNrO3Sgkg8E57-3FBAB8')

# compliment = [
#     'Бетиндин жарымын кетирчи ато албай коет!',
#     'Кунуго сигарет чегип жургондойсунго',
#     'Шалпыйбай жылмайган суротунду кетирчи',
#     'Капатан жакшылык корбогондой го',
#     'Айииий ай бугун ажайыпсынго',
# ]
#
# @bot.message_handler(commands=['start'])
# def start(message):
#     t = f'Саламатсызбы {message.from_user.first_name}!'
#     bot.send_message(message.chat.id, t)
#
# @bot.message_handler(content_types=['text'])
# def set_user(message):
#     if message.text == 'Hi':
#         bot.send_message(message.chat.id, 'Кандайсын алтышка')
#     elif message.text == 'Pic':
#         bot.send_photo(message.chat.id, open('media/img/animated_logo.webp', 'rb'))
#     else:
#         bot.send_message(message.chat.id, 'Мен сизди тушунбой жатам')
#
# @bot.message_handler(content_types=['photo'])
# def handler_photo(message):
#     # compliments = random.choice(compliment)
#     bot.send_message(message.chat.id, random.choice(compliment))

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('Поздороваться')
    btn2 = types.KeyboardButton('Задать вопрос')
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, text="Выбери  кнопки ниже!", reply_markup=markup)


@bot.message_handler(content_types=['text'])
def func(message):
    if (message.text == "Поздороваться"):
        bot.send_message(message.chat.id,text=f" Привеет... {message.from_user.first_name}, Я помощник ментора!")

    elif (message.text == "Задать вопрос"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 =  types.KeyboardButton(" Кто мой создатель?")
        btn2 = types.KeyboardButton( " Что я могу?")
        btn3 = types.KeyboardButton(" Вернуться в главное меню!")
        markup.add(btn1, btn2, btn3)
        bot.send_message(message.chat.id, text="Выбери вопрос", reply_markup=markup)
    elif (message.text == "Вернуться в главное меню!"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bnt1 = types.KeyboardButton("Поздороваться")
        bnt2 = types.KeyboardButton("Задать вопрос?")
        markup.add(bnt1,bnt2)
        bot.send_message(message.chat.id, text="Вы вернулись в главное меню!", reply_markup=markup)








bot.polling(none_stop=True)
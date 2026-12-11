from telebot import *
from config import api

bot = telebot.TeleBot(api, parse_mode=None)

voprosi = {"Как оформить заказ?" : "Для оформления заказа, пожалуйста, выберите интересующий вас товар и нажмите кнопку 'Добавить в корзину', затем перейдите в корзину и следуйте инструкциям для завершения покупки.",
        "Как узнать статус моего заказа?": "Вы можете узнать статус вашего заказа, войдя в свой аккаунт на нашем сайте и перейдя в раздел 'Мои заказы'. Там будет указан текущий статус вашего заказа.",
		"Как отменить заказ?" : "Если вы хотите отменить заказ, пожалуйста, свяжитесь с нашей службой поддержки как можно скорее. Мы постараемся помочь вам с отменой заказа до его отправки.",
		"Что делать, если товар пришел поврежденным?" : "При получении поврежденного товара, пожалуйста, сразу свяжитесь с нашей службой поддержки и предоставьте фотографии повреждений. Мы поможем вам с обменом или возвратом товара.",
		"Как связаться с вашей технической поддержкой?" : "Вы можете связаться с нашей технической поддержкой через телефон на нашем сайте или написать нам в чат-бота.",
		"Как узнать информацию о доставке?" : "Информацию о доставке вы можете найти на странице оформления заказа на нашем сайте. Там указаны доступные способы доставки и сроки."}

prog = []
prod = []


@bot.message_handler(content_types=["text"])
def nums(message):
    text = message.text
    if text.isdigit():
            if "1" in text:
                bot.reply_to(message,{voprosi["Как оформить заказ?"]})
                user_id = message.from_user.id
                username = bot.get_chat_member(user_id, user_id).user.username
                if message.from_user.id in prod:
                    bot.reply_to(message, f"пользователь id : {user_id} username : @{username} спросил 'Как оформить заказ?'")
                else:
                     pass
            elif "2" in text:
                bot.reply_to(message,{voprosi["Как узнать статус моего заказа?"]})
                user_id = message.from_user.id
                username = bot.get_chat_member(user_id, user_id).user.username
                if message.from_user.id in prod:
                    bot.reply_to(message, f"пользователь id : {user_id} username : @{username} спросил 'Как узнать статус моего заказа?'")
                else:
                     pass
            elif "3" in text:
                bot.reply_to(message,{voprosi["Как отменить заказ?"]})
                user_id = message.from_user.id
                username = bot.get_chat_member(user_id, user_id).user.username
                if message.from_user.id in prod:
                    bot.reply_to(message, f"пользователь id : {user_id} username : @{username} спросил 'Как отменить заказ?'")
                else:
                     pass
            elif "4" in text:
                bot.reply_to(message,{voprosi["Что делать, если товар пришел поврежденным?"]})
                user_id = message.from_user.id
                username = bot.get_chat_member(user_id, user_id).user.username
                if message.from_user.id in prod:
                     bot.reply_to(message, f"пользователь id : {user_id} username : @{username} спросил 'Что делать, если товар пришел поврежденным?'")
                else:
                     pass
            elif "5" in text:
                bot.reply_to(message,{voprosi["Как связаться с вашей технической поддержкой?"]})
                user_id = message.from_user.id
                username = bot.get_chat_member(user_id, user_id).user.username
                if message.from_user.id in prog:
                    bot.reply_to(message, f"пользователь id : {user_id} username : @{username} спросил 'Как связаться с вашей технической поддержкой?'")
                else:
                     pass
            elif "6" in text:
                bot.reply_to(message,{voprosi["Как узнать информацию о доставке?"]})
                user_id = message.from_user.id
                username = bot.get_chat_member(user_id, user_id).user.username
                if message.from_user.id in prod:
                    bot.reply_to(message, f"пользователь id : {user_id} username : @{username} спросил 'Как узнать информацию о доставке?'")
                else:
                     pass
            
    else:
        def echo_all(message):
                sp = 1
                soob = ""
                for i in voprosi:
                    soob = soob + " " + str(sp) + ":" + " " + i + "\n"
                    sp=sp+1
                bot.reply_to(message,f"выберите вариант(цифру):\n\n{soob}")
        echo_all(message)
			
print(1)
bot.polling()
# 3 реализовать по тесту каждый ответ - число от 1 до 3 и слаживая все числа человеку выдают его работу
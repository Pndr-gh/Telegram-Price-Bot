from typing import Final
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import data_finder
#--------------------------------------------------
TOKEN: Final = "7585751241:AAHJTc2on9tomGKYrXB0ew8-bYBzi0B4mUs"
BOT_USERNAME: Final = "@Pndr_price_bot"
bot = telebot.TeleBot(TOKEN)
userState = {}
def main_menu():
    keyboard = InlineKeyboardMarkup()
    button1 = InlineKeyboardButton("قیمت ارز", callback_data= "currencyP")
    button2 = InlineKeyboardButton("قیمت کریپتو", callback_data= "cryptoP")
    button3 = InlineKeyboardButton("تبدیل تومان به دلار", callback_data= "convert")
    keyboard.row(
        button1
    )
    keyboard.row(
        button2
    )
    keyboard.row(
        button3
    )
    return keyboard
def Menu1():
    keyboard = InlineKeyboardMarkup()
    returnButton = InlineKeyboardButton("بازگشت", callback_data="return_main")
    keyboard.add(returnButton)
    return keyboard
def Menu2():
    keyboard = InlineKeyboardMarkup()
    returnButton = InlineKeyboardButton("بازگشت", callback_data="return_main")
    keyboard.add(returnButton)
    return keyboard
def Menu3():
    keyboard = InlineKeyboardMarkup()
    button1 = InlineKeyboardButton('دلار به تومان', callback_data= "d_t")
    button2 = InlineKeyboardButton('تومان به دلار', callback_data= "t_d")
    returnButton = InlineKeyboardButton("بازگشت", callback_data="return_main")
    keyboard.row(
        button1
    )
    keyboard.row(
        button2
    )
    keyboard.row(
        returnButton
    )
    

    return keyboard
def subMenu3_1():
    keyboard = InlineKeyboardMarkup()
    returnButton = InlineKeyboardButton("بازگشت", callback_data="return_menu3")
    keyboard.add(returnButton)
    return keyboard
def subMenu3_2():
    keyboard = InlineKeyboardMarkup()
    returnButton = InlineKeyboardButton("بازگشت", callback_data="return_menu3")
    keyboard.add(returnButton)
    return keyboard

currencyDc = None
tmp = None
@bot.message_handler(commands= ['start'])
def start_handle(message):
    bot.send_message(message.chat.id, "سلام به PriceBot خوش اومدی!😁", reply_markup= main_menu())
    userMessage = message.message_id

@bot.callback_query_handler()
def button_answer(call):
    user_id = call.from_user.id
    chat_id = call.message
    if call.data == "currencyP":
        pricesDc = data_finder.find_price_1()
        tmp = ''
        for x in pricesDc:
            tmp += x + " : " + pricesDc[x] + '\n \n'
        
        bot.edit_message_text(chat_id= call.message.chat.id, message_id= call.message.message_id, text= tmp, reply_markup=Menu1())
    elif call.data == "cryptoP":
        pricesDc = data_finder.find_price_2()
        tmp = ''
        for x in pricesDc:
            tmp += x + " : " + pricesDc[x] + '\n \n'
        bot.edit_message_text(chat_id= call.message.chat.id, message_id= call.message.message_id, text= tmp, reply_markup=Menu2())
    elif call.data == "convert":
        tmp = "نوع تبدیل ارز را انتخاب کنید"
        bot.edit_message_text(chat_id= call.message.chat.id, message_id= call.message.message_id, text= tmp, reply_markup=Menu3())
    elif call.data == "d_t":
        tmp = "مقدار را به دلار وارد کنید"
        userState[user_id] = "waiting_for_dollar"
        bot.edit_message_text(chat_id= call.message.chat.id, message_id= call.message.message_id, text= tmp, reply_markup=subMenu3_1())
    elif call.data == "t_d":
        tmp = "مقدار را به تومان وارد کنید"
        userState[user_id] = "waiting_for_tomman"
        bot.edit_message_text(chat_id= call.message.chat.id, message_id= call.message.message_id, text= tmp, reply_markup=subMenu3_2())
    elif call.data == "return_main":
        tmp = ":منو اصلی. انتخاب کنید"
        bot.edit_message_text(chat_id= call.message.chat.id, message_id= call.message.message_id, text= tmp, reply_markup=main_menu())
    elif call.data == "return_menu3":
        tmp = "نوع تبدیل ارز را انتخاب کنید"
        bot.edit_message_text(chat_id= call.message.chat.id, message_id= call.message.message_id, text= tmp, reply_markup=Menu3())

@bot.message_handler()
def input_handler(message):
    currencyDc = data_finder.find_price_1()
    user_id = message.from_user.id
    if user_id not in userState:
        return
    state = userState[user_id]
    if state == "waiting_for_dollar":
        answer = f"{format(int(currencyDc['دلار'].replace(",", "")) / 10 * float(message.text), ",")} تومان"
        bot.send_message(message.chat.id, answer)
        bot.send_message(message.chat.id, "مقدار را به دلار وارد کنید", reply_markup=subMenu3_1())
    elif state == "waiting_for_tomman":
        answer = f"{format(float(message.text) / int(currencyDc['دلار'].replace(",", "")) * 10, ",")} دلار"
        bot.send_message(message.chat.id, answer)
        bot.send_message(message.chat.id, "مقدار را به تومان وارد کنید", reply_markup=subMenu3_2())

    
        
        


bot.polling()
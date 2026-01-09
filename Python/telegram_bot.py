import telebot
import socket

BOT_TOKEN = '8503039745:AAEb-OACOvICqwztCQD0THPxi9f_h7gzuVQ'
CHAT_ID = '5996719385'

bot = telebot.TeleBot(BOT_TOKEN)

PORT = 11800
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('0.0.0.0', PORT))
server_socket.listen(5)

print(f"SERVER ON")
print(f"PORT: {PORT}")

bot.send_message(CHAT_ID, "SYSTEM INIT SUCCESS")

while True:
    try:
        client_socket, addr = server_socket.accept()
        print(f"Arduino Connected: {addr}")
        
        data = client_socket.recv(1024).decode('utf-8')
        if data:
            print(f"Message: {data}")
            bot.send_message(CHAT_ID, f"WARNING: SOMEONE DETECTED [{data}]")
            
        client_socket.close()
    except Exception as e:
        print(f"ERROR: {e}")

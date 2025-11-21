import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

load_dotenv()

email = os.getenv("EMAIL_ADDRESS")
password = os.getenv("EMAIL_PASSWORD")


uncompleted_modules = ["Основы Python", "Github", "API"] 
completed_modules = ["Командная строка", "Введение в Python", "Введение в JS", "WEB-разработка"] 
time = "4 года" 

server = smtplib.SMTP_SSL('smtp.yandex.ru', 465)
server.ehlo()
server.login(email, password)

text_completed_moduls = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {completed_modules}! Сейчас я работаю над модулями {uncompleted_modules}. Обучение мне нравится, я получил море знаний!"
text_uncompleted_moduls = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями {uncompleted_modules}. Пока что я улучшаю свои навыки и узнаю много нового!"

msg = MIMEMultipart()
msg["From"] = email
msg["To"] = email
msg["Subject"] = "Отчет об успеваемости в школе"

answer = input("Есть ли у вас завершенные модули? да/нет. ").lower()
if answer == "да" or "+":
    msg.attach(MIMEText(text_completed_moduls, "plain"))
else:
    msg.attach(MIMEText(text_uncompleted_moduls, "plain"))

server.sendmail(msg["From"], msg["To"], msg.as_string())
server.quit()
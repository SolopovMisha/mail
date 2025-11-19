import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

load_dotenv()

email = os.getenv("EMAIL_ADDRESS")
password = os.getenv("EMAIL_PASSWORD")


uncompleted_modules = ["ПОТОМ1"] 
completed_modules = ["ПОТОМ2"] 
time = "4 года" 

server = smtplib.SMTP_SSL('smtp.yandex.ru', 465)
server.ehlo()
server.login(email, password)

message_text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {completed_modules}! Сейчас я работаю над модулями {uncompleted_modules}. Обучение мне нравится, я получил море знаний!"

msg = MIMEMultipart()
msg["From"] = email
msg["To"] = email
msg["Subject"] = "Отчет об успеваемости в школе"
msg.attach(MIMEText(message_text, "plain"))

server.sendmail(msg["From"], msg["To"], msg.as_string())
server.quit()
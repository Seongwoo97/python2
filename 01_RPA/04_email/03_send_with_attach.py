# 첨부파일과 함께 메일 발송

from account import *
import smtplib
from email.message import EmailMessage

#1. 이메일 객체 생성
msg = EmailMessage()

#2. 제목 / 발신자 / 수신자 / 본문내용
msg['Subject'] = '첨부파일 테스트 메일입니다'
msg['From'] = EMAIL_ADDRESS
msg['To']= 'clmam90@gmail.com'
msg.set_content('첨부파일을 보냅니다. 확인부탁드립니다')

#3. 첨부파일 전송 위해 파일을 binary mode(2진수)로 읽어와야 함. 파일 타입(mime type)을 전송할 때 명시해야 함.
with open('./04_email/aaa.png', 'rb') as file:
    msg.add_attachment(file.read(), maintype='image', subtype='png', filename=file.name) # (파일 데이터 bytes, MIME type(main, sub), 파일명) # 마임타입 종류를 알고싶다면.. 검색 MIME type list

with open('./04_email/aaa.pdf', 'rb') as file:
    msg.add_attachment(file.read(), maintype='application', subtype='pdf', filename=file.name)

with open('./04_email/aaa.xlsx', 'rb') as file:
    #msg.add_attachment(file.read(), maintype='application', subtype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', filename='file.name')
    # or
    msg.add_attachment(file.read(), maintype='application', subtype='octet-stream', filename= file.name)

#4. SMTP 객체를 생성하여 이메일 메시지 전송
with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

    smtp.send_message(msg)

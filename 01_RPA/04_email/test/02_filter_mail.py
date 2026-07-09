# RPA 프로젝트 수행과제

# AI ACADEMY 에서 모의 면접을 수강생분들을 대상으로 진행합니다.
# 참여신청은 이메일을 통해서 가능하며 메일 수신 시간 기준으로 선착순 3명이 선정 됩니다.
# 아래 조건에 해당하는 메일을자동으로 조회하여 선정되신 분들께는 선정 안내 메일을,
# 선정되지 못한 분들께는 대기 번호 안내 메일을 자동으로 발신하고,
# 선정된 3명의 명단과 대기자 명단을 엑셀 파일로 저장하는 자동화 프로그램을 작성하시오.

# [신청 메일 양식]
# 제목 : 모의 면접 신청합니다.
# 본문 : 과정명 / 이름 / 전화번호 뒤 4자리 (예) aix / 홍길동 / 1234
# [실행 결과를 테스트 하기 위해 6명의 신청 메일을 자동으로 전송하는 자동화코드 작성 01_send_apply_mail.py]

# [선정 안내 메일]
# 제목 : [선정] 모의 면접 신청
# 본문 : OOO님 축하드립니다. 모의면접 대상자로 선정되셨습니다. ( 선정순번 1번 )

# [탈락 안내 메일]
# 제목 : [탈락] 모의 면접 신청
# 본문 : OOO님 모의 면접 대상자에 아쉽게도 선정되지 못했습니다.
# 취소 인원이 발생하는 경우 연락드리겠습니다. ( 대기순번 3번 )

# [선정 명단 엑셀]
# 순번 | 과정명 | 이름 | 전화번호
# 1 | aix | 손흥민 | 1234
# 2 | web | 김민재 | 5678
# 3 | aix | 류현진 | 1111

# [대기자 명단 엑셀]
# 순번 | 과정명 | 이름 | 전화번호
# 1 | aix | 박찬호 | 2222
# 2 | web | 김연아 | 3333
# 3 | design | 박세리 | 4444

# [ # 수행과제를 모두 실행하는 자동화코드 작성 02_filter_mail.py]

from account import EMAIL_ADDRESS, EMAIL_PASSWORD
import smtplib
from imap_tools import MailBox
from openpyxl import Workbook

from pathlib import Path
from email.message import EmailMessage
import time

sends= [
    ['aix','손흥민','1234'],
    ['web','김민재','5678'],
    ['aix','류현진','1111'],
    ['aix','박찬호','2222'],
    ['web','김연아','3333'],
    ['aix','박세리','4444'], 
    ]

receiver= EMAIL_ADDRESS

with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.ehlo()

    smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

    for e in sends:

        msg= EmailMessage()

        msg['Subject'] = '모의 면접 신청합니다.'
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = receiver

        msg.set_content (f"{e[0]} / {e[1]} / {e[2]}")
        
        smtp.send_message(msg)

        print(f'{e[1]} 모의 면접 신청 메일 전송 완료')

        time.sleep(1)

print("전체 메일 전송 완료")

pass_wb = Workbook()
pass_sheet= pass_wb.active
pass_sheet.title='선정 명단'
pass_sheet.append(['순번', '과정명', '이름', '전화번호'])

fail_wb = Workbook()
fail_sheet= fail_wb.active
fail_sheet.title='선정 명단'
fail_sheet.append(['순번', '과정명', '이름', '전화번호'])

BASE_DIR = Path(__file__).resolve().parent

# with MailBox('imap.gmail.com', 993).login(EMAIL_ADDRESS, EMAIL_PASSWORD, initial_folder="INBOX")as mailbox:
#         for msg in mailbox.fetch(limit=50, reverse=True):
   
#             if "모의 면접 신청합니다" in msg.subject:
with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
                    smtp.ehlo()
                    smtp.starttls()
                    smtp.ehlo()

                    smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

                    for index, e in enumerate(sends, start=1):
                        course = e[0]
                        name = e[1]
                        phone = e[2]

                        msg= EmailMessage()
                        msg['From'] = EMAIL_ADDRESS
                        msg['To'] = receiver

                        if index <= 3:

                            msg['Subject'] = '[선정]모의 면접 선정'

                            msg.set_content (f"{e[1]}님 축하드립니다. 모의면접 대상자로 선정되셨습니다. (선정순번{index})")
                        

                            smtp.send_message(msg)

                            print(f'{e[1]}님 선정 메일 전송 완료')

                            pass_sheet.append([index, course, name, phone])
                            print(f'{e[1]}님 명단 등록 완료')

                            time.sleep(1)

                        else:
                                
                                wait_number= index-3

                                msg['Subject'] = '[탈락]모의 면접 선정'

                                msg.set_content (f"{e[1]}님 모의 면접 대상자에 아쉽게도 선정되지 못했습니다 \n 취소 인원이 발생하는 경우 연락드리겠습니다. (대기순번{wait_number})")
                                    
                                smtp.send_message(msg)

                                print(f'{e[1]}님 탈락 안내 메일 전송 완료')

                                fail_sheet.append([wait_number, course, name, phone])
                                print(f'{e[1]}님 명단 등록 완료')

                                time.sleep(1)

pass_wb.save(BASE_DIR / './pass.xlsx')
fail_wb.save(BASE_DIR / './fail.xlsx')

pass_wb.close()
fail_wb.close()


# [수행과제] Selenium 을 이용하여 아래 업무를 자동으로 수행하는 프로그램을 작성하시오

# 1. https://www.w3schools.com 접속 (URL 은 구글에서 w3schools 검색)
# 2. 화면 중간 LEARN HTML 클릭
# 3. 상단 메뉴 중 HOW TO 클릭
# 4. 좌측 메뉴 중 Contact Form 메뉴 클릭
# 5. 입력란에 아래 값 입력
   
#    First Name : 홍
#    Last Name : 길동
#    Country : USA
#    Subject : 자동화 수행 완료!
#    ※ 위 값들은 변수로 미리 저장해두세요
   
# 6. 3초 대기 후 Submit 버튼 클릭
# 7. 3초 대기 후 브라우저 종료

# (공통)모든 작업 사이 1초씩 대기

import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options= Options()
# options.add_experimental_option('detach', True)

chrome= webdriver.Chrome(options)
chrome.get('https://www.w3schools.com/')
time.sleep(1)

chrome.find_element(By.XPATH, '//*[@id="main"]/div[2]/div/div[1]/a[1]').click()
time.sleep(1)

chrome.find_element(By.XPATH, '//*[@id="subtopnav"]/a[12]').click()
time.sleep(1)

chrome.find_element(By.XPATH, '//*[@id="leftmenuinnerinner"]/a[120]').click()
time.sleep(1)


First_Name = '홍'
Last_Name = '길동'
Subject = '자동화 수행 완료!'


input1= chrome.find_element(By.XPATH, '//*[@id="fname"]')
input1.send_keys(First_Name)
time.sleep(0.5)

input2= chrome.find_element(By.XPATH, '//*[@id="lname"]')
input2.send_keys(Last_Name)
time.sleep(0.5)

chrome.find_element(By.XPATH, '//*[@id="lname"]').click()
time.sleep(0.5)
chrome.find_element(By.XPATH, '//*[@id="country"]/option[3]').click()
time.sleep(0.5)

input4= chrome.find_element(By.XPATH, '//*[@id="main"]/div[3]/textarea')
input4.send_keys(Subject)
time.sleep(3)

chrome.find_element(By.XPATH, '//*[@id="main"]/div[3]/a').click()
time.sleep(3)

chrome.close()


#[수행과제] '문서'폴더 안에 특정 파일형식의 파일을 찾아서 클릭하여 실행되도록..[locateAllOnScreen()기능 필요]
#제어문

#1. 조건문 if, if-else, if-elif -- JS와 다르게 {}를 사용하지 않고 ':' 과 들여쓰기로 영역을 구분함

age=25
if(age<20):
    print('미성년')
print('여기는 if와 상관없이 출력')
print()

#if-else
age = 28
if(age<20):
    print("끄지라")
else:
    print("어서옵쇼")

# if-elif
score= 75
if(90<=score<=100):
    print('A학점입니다')
    print("\"굿\"")
elif(score>=80):
    print("B학점입니다")
    print('\"오\"')
elif(score>=70):
    print("C학점입니다")
    print('\"엄\"')
elif(score>=60):
    print("D학점입니다")
    print('\"엥\"')
else:
    print("F학점입니다")
    print('\"ㅎ\"')
print()

#특이한 키워드 pass -- 개발 중에 잠시 미완성일 때 사용
a= 100
if(a<100):
    print('aaa')
elif(a<200):
    pass
elif(a<300):
    pass
# 먼저 구조를 만들고 세부 내용을 작성할 때 유용

# if 조건식의 소괄호()를 생략할 수 있음 (생략하는 경우가 더 많음)
if a<10:
    print('aaa')
elif a<20:
    print('bbb')

print()
print('-' * 30)
print()

#2. 새로 생긴 문법. 분기문 match-case [JS의 switch-case 와 비슷]
menu = 1
match menu:
    case 1:
        print('hello')
    case 2:
        print('nice to meet you')
        # menu 가 (case) N 이면 ~ 하게 해라!
    case 3|4: # 3 또는 4
        print("how are you today?")
        # 여러 개를 한 번에 지정할 수도 있다!
    case _ : # 위 경우 말고 나머지 전부
        print("wrong number answer")

print()
print('-' * 30)
print()

#3. 반복문 while
a=0
while(a<5):
    print('aaa')
    a+=1

level=1
while True:
    print('level:', level)
    level += 1
    if(level>10):
        break #반복문 멈추기
print()

#4. 반복문 for -- 소괄호()를 쓰면 에러 (대량의 데이터를 요소개수만큼 반복 수행)
aaa=[10, 20, 30, 40, 50] #list
for n in aaa:
    print(n)
print()

#0부터 9까지의 숫자를 반복하고 싶다면
for n in range(10): #0부터 9까지의 숫자들을 만들어줌.
    print(n)
print()

for n in range(5,10): #5부터 9까지의 숫자들을 만들어줌.
    print(n)
print()

for n in range(1, 51, 2): #1부터 50까지 2씩 증가
    print(n)
print()

for n in range(10, 0, -1): #10부터 1까지 1씩 감소
    print(n)
print()

# 기타 제어문 : break, continue
for n in range(1, 11):
    if n==5:
        break
    print("n : ", n)
print()

for n in range(1, 11):
    if n==5:
        continue # 현재 번째 작업을 더이상 하지 않고 다음 번호로 넘어가기.
    print("n : ", n)

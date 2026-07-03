# 변수 : 데이터를 저장하는 작은 공간(문자)

# 변수에 담을 데이터의 종류들마다 명칭이 있음. 이를 자료형 data type 이라고 함.
# 파이썬의 자료형 종류
#1. 기본 자료형 : int, float, str, bool
#2. 배열 자료형 : list, tuple, dict(dictionary)
#3. None : nothing

# 자료형 별 데이터의 표기 모습 확인
print(10) # int
print(3.14) # float
print(True) # bool
print("Hello") # str

# 변수 선언 : 그냥 변수명과 = 대입연산자로 값을 대입하면 됨. (스네이크_표기법_권장)
a= 100
print(a)

b= 3.14
print(b)

c= True
print(c)

d= "sam"
print(d)

e="robin"
print(e)

f=None
print(f)

# 변수 자료형 확인
print ( type(a) )
print ( type(b) )
print ( type(c) )
print ( type(d) )
print ( type(e) )
print ( type(f) )
print()

# 변수이기에 가지고 있는 값을 바꿀 수 있음. 자료형이 달라도 됨 (동적타입언어 특성)
a='nice' #int --> str
print(a)
print( type(a) )
print()

# 변수는 한번에 1개의 값만 가질 수 있음. 그런데 여러 개를 대입해도 에러가 안 남
a = 100, 200
print(a)
print(type(a)) # int가 아니라.. tuple 타입임. 즉 변수는 tuple 1개를 가진 것과 같음.
print(a[0])
print(a[1])
print()

# 여러개의 변수에 여러개의 값을 한번에 대입 가능
a,b= 100,200 # 실제로는 튜플의 구조분해할당임.
print(a, type(a))
print(b, type(b))

# 당연히 대입 양쪽의 개수가 같아야 함.
#a, b= 100 # error!
#a, b = 100, 200, 300 # 이것도 error!

# 문자열 타입 데이터만의 연산자 3개 +, *, []
print("aa" + "bb") # 산술 연산이 아니라.. 결합 연산
print("Hello" * 3) # 반복 연산자 - "Hello"를 3번 붙이기!

s= "Good" * 5
print(s)
print()

# 문자열 인덱싱 / 슬라이싱 연산자 [] _ 매애애애애우우우우우 많이 씀!

print("Hello world"[1]) # 1번 인덱스 위치의 한글자 추출 - 'e'
print("Hello world"[1:7]) # 1번 인덱스부터 7번 전까지의 글자 추출 - 'ello w'
print("Hello world"[1:]) # 1번 인덱스부터 끝까지의 글자 추출 - 'ello world'
print("Hello world"[:7]) # 처음부터 7번 전까지의 글자 추출 - 'Hello w'
print("Hello world"[-1]) # 뒤에서부터 첫번째 인덱스 위치의 한글자 추출 = 'd' (뒤로 가는 건 1부터 시작. 애초 0은 첫번째잖아..?)
print("Hello world"[-5]) # 뒤에서부터 다섯번째 인덱스 위치의 글자 추출 - 'w'
print("Hello world"[:-1]) # 마지막 요소만 빼고 모두 추출 - 'Hello worl'
print()

# 문자열의 글자수를 확인
s= "machine learning"
print(len(s)) # 16
print()

# 문자열 데이터는 가장 많이 사용하는 데이터 유형
# 그래서 문자열이 가진 주요 기능 함수들을 확인해보자
print("{}만원".format(5000))
print("Hello".upper())
print("HELLO".lower())
print("    Hello world    ".strip()) # 양쪽 공백 없애기, 글자 중간에 있는 공백은 안 없앰.
print("Hello world. andoid. ios. web".find('ios')) # 찾은 글자의 첫번째 자리 인덱스번호
print("Hello world. andoid. ios. web".find('mac')) # 못 찾으면 -1
print()

# csv 데이터에서 , 기준으로 글씨를 분리시키기
csv= "Sam,20,seoul"
values= csv.split(',')
print(type(values)) # 리스트
print(values[0], type(values[0])) 
print(values[1], type(values[0]))
print(values[2], type(values[0]))
# 이렇게 나뉜 것들은 형태 불문 모두 str

# 특정 글자가 포함되어 있는지 여부 (bool)
print("Sam" in csv) # True
print("Robin" in csv) # False
print()

# 문자열 데이터를 만들 때 3따옴표.. '''. """
print('''
이 안에 쓰면
      써져 있는 고대로
    줄바꿈도 가능
이렇게
''')

# 위 3따옴표는 함수의 doc string 에 활용하는 경우가 많음
# (doc string: 함수를 설명하는 글씨 -- AI가 이 글씨를 확인하여 답변에 사용할 수 있음)
# AI에게 제공하는 프롬프트를 자세히 길게 쓸 때 많이 활용
promt="데이터 분석해줘"
promt_eng='''
[역할]
너는 데이터 분석가야

[제한사항]
초등학생도 이해하게 분석 결과를 알려줘
'''

# 3.5버전 이상에서 새로 등장한 자료형 힌트
score : int = 10 #score 변수가 int형을 가지도록 만들었다고 표식!

def aaa(message:str, a:int, b:bool, c):
    print(message)


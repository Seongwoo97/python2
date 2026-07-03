# 함수 - 코드가 써있는 영역.. 함수 호출을 통해 코드가 실행되도록!

# 함수를 '정의'한다_define!
def show():
    print('show function')
    print('aaa')
    print()
print()

# 함수를 호출해야 작동한다
show()
show()

# 파라미터를 전달받는 함수
def output(a,b):
    print('a:', a)
    print('b:', b)

output(10,20)
#output(100) #error
#output(10, 20, 30) #error

# 혹시 같은 이름의 함수를 또 정의하면? .. 이전 함수는 없어지고 새로운 함수로 갱신됨
# 단, JS와는 다르게, 신규 생성 함수 위의 코드까지는 이전 함수가 동작함
def output():
    print('이건 새로 만든 output function')

output()
#output(10,20) #error
# 함수가 갱신되면 이전에 됐던 게 이후론 안 될 수 있으니 주의할 것.
# 이름에 오리지널리티를 확실하게 부여해야..

# 파라미터에 default value 지정 가능
def display(a = 1,b = 2): # 기본값 지정
    print('a: ' , a)
    print('b: ', b)

display(100, 200)


display(100) #원래는 error, 그러나 a와 b의 기본값을 지정했기 때문에 a= 100, b=2 가 된다
display()
display(b=200)
# 모두 동일하게 기본값 기준으로 진행됨.
print()

# 리턴을 해주는 함수
def sum(a,b):
    return a+b

num = sum(5,3)
print(num)
print()

# return은 함수영역의 실행을 멈추고 돌아가라는 키워드
def aaa():
    print('aaa function')
    return # 이 뒤로 함수 영역에 써있는 글씨는 실행되지 않음
    print('aaaaaaaaaaaaaaaa') # 이렇게 반투명하게 표시. 출력되지 않지만 에러는 안 남.

aaa()
# return할때 값을 주지 않았는데.. 혹시 대입받으면? 뭔가 올까? 안오면.. None
m = aaa()
print(m)
print()

#return에 값을 여러 개 할 수 없지만.. 여러 개를 쓰면 자동으로 tuple로 묶어 리턴함.
def bbb():
    return 100, 200, 300 

n1, n2, n3 = bbb()
print(n1, n2, n3)

# 람다 lambda 함수. -- 함수 코드의 간단 표현 [ JS의 화살표 함수와 비슷하다
#1) 간단한 함수
def eee(n):
    return n*10
num = eee(3)
print(num)
print()

#2) 람다 함수
eee= lambda n:n*10
num = eee(4)
print(num)
print()
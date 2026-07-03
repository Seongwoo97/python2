# 파이썬 배열 [ 리스트, 튜플, 딕셔너리]

#  1. list [] -- 값 추가 / 삭제 / 변경이 가능한 리스트, 인덱스 번호 자동 부여, 중복 데이터 허용
aaa= [10, 20, 30, 40] # [요소0, 요소1, 요소2..] / 요소n 의 n 은 '인덱스' 라 불린다
print(aaa) # 리스트를 출력하면 []로 묶어서 요소값을 출력해줌

# 요소값 사용
print(aaa[0])
print(aaa[1])
print(aaa[2])
print(aaa[3])
#print(aaa[4]) # error. 리스트에 없는 인덱스를 쓰면 안 된다

# 요소값 변경
aaa[0] = 100
print(aaa)

# 새로운 요소 추가
aaa.append(50) # 가장 뒤에 추가
print(aaa)

# 특정 위치에 삽입하기
aaa.insert(0, 1000)
print(aaa)

# 요소를 삭제해보자 - remove(), del, clear()
aaa.remove(100)
print(aaa)

# aaa.remove(1590) # 없는 수를 지우려고 하면 에러남.
# print(aaa)

# 요소의 인덱스번호로 제거하고 싶다면?
del aaa[2] # 3번째 요소가 사라짐 (30)
print(aaa)

aaa.clear() # 모든 요소 삭제
print(aaa)

# 요소 개수를 알아보자
print (len(aaa))
print()

# 요소의 자료형이 달라도 됨.
aaa= [10, 3.14, False, 'sam']
print(aaa)

for e in aaa:
    print(e)

# 리스트 주요 기능함수들 소개 -- 실제 리스트에 영향을 줌
aaa.reverse()
print(aaa)
print()

# 숫자 오름차순으로 정렬_sort
aaa=[4, 15, 7, 2, 16, 4, 10]
aaa.sort()
print(aaa)

# sort 된 리스트는 다시 바뀌지 않고 그대로 남음.
print(aaa.index(7))

print( 7 in aaa) # True
print( 70 in aaa) # False
print( 7 not in aaa ) # Flase

# 4 가 aaa 리스트 안에 몇 개나 들어있는지 length를 구해줌
print(aaa.count(4))

print( aaa.pop(2) )
# aaa의 2번 인덱스값의 요소를 뽑아온다
print(aaa)
# pop으로 aaa에서 뽑아낸 요소는 리스트에서 사라진다

aaa = [10, 20, 30]
bbb = [4, 5, 6]

aaa.extend(bbb) # aaa 배열에 bb 배열의 요소를 한방에 붙이기
print(aaa)

#.extend()는 잘 사용 안 함. 리스트도 + 연산자로 결합 가능
ccc = [23, 64, 46]
print(aaa + ccc)
# 단, 원문 내용은 바뀌지 않음
print(aaa)

aaa = aaa + ccc
print(aaa)
# 이러면 원문이 갱신된다
print()

#2차원 리스트
aaa= [[10,20,30], ['a','b','c'], [400,500,600]]
print(aaa)
print(aaa[0])
print(aaa[1])
print(aaa[2])
print(aaa[0][1]) # 리스트 안의 리스트를 출력
print()

# 2차원 리스트를 활용한 2중 리스트
for list in aaa:
    for e in list:
        print(e, end='  ')
    print()
print()

#-----------------------------------------------------------------

#2. tuple () - 값의 추가 / 삭제 / 변경 모두 불가!


bbb= (10, 20, 30)
print(bbb)

print(bbb[0])
print(bbb[1])
print(bbb[2])

# 튜플은 값 변경 불가
#bbb[0] = 100   # error
#bbb.append     # error!!!

#---------------------------------------------------------------

#3. dictionary {} - 인덱스번호 대신 식별자 key를 사용하는 배열. 값 추가 / 삭제 / 변경 가능
ccc = {'name' : 'sam', 'age': 20, 'address' : 'seoul'}
print(ccc)

#각 요소 사용 (인덱스번호 대신 키 사용)
print(ccc['name'])
print(ccc['age'])
print(ccc['address'])

ccc['age'] = 25
print(ccc)

# 새로운 식별자로 요소 추가 가능
ccc['email'] = 'aa@aaa.com'
print(ccc)

# 요소 제거는 키 값으로 지워야 함
del ccc['email']
print(ccc)

ccc.clear
print(ccc)

ccc= {'name':'sam', 'age':20, 'address':'busan'}
# 특정 요소의 식별자가 있는지 확인 가능

if 'name' in ccc:
    print('이름 :', ccc['name'])

# 존재하지 않는 식별자를 사용하면 에러
#print(ccc['tell']) # error
print()

# if 문으로 검사하기 귀찮으면.. get() 함수 이용
print(ccc.get('name'))
print(ccc.get('tel')) #None --- 에러 없음.
print()

# 반복문으로 요소값들 가져오기
for key in ccc: #식별자가 전달됨
    print(ccc[key])
print()

print( type(aaa) )
print( type(bbb) )
print( type(ccc) )


"""
1. 숫자형 

 - 정수형 integer
 - int
 - int()



# 실수형(소수형) float

"""
a = 123
b = 100
print(a+b)

## 이거 중요
a = a + 1 # 등호는 등호가 아니다. 등호는 ==
a

type(a)

a = 123
c = 100.0
type(c)

# 정수형으로 바꾸기
a+c
int(a+c)

# 실수형으로 바꾸기
b = 100
float(b)
float("100")

int("100")
int("Hello")

a = "100" 
b = "10"
a+b 

1,2,3,4,5,6,7,8,9,A,B,C,D,E,F

  0x1A 
  0x2A     2*16 + 10
  0x22A    2*16*16  + 2*16 + 10
  0xFF     15*16 + 15

# 연산기호
2*3
2**3

23 % 3  # 나머지는 %
23 // 3


a = 3
b = 5 
a**b % 7

3 % 2 
4 % 2 

a = 3

a = int(input("숫자를입력하세요: "))
if a%2 == 1:
    print("홀수입니다")
if a%2 == 0:
    print("짝수입니다")

a = 100
a = a + 1

a += 2   # 1 만큼 증가
a

a -= 1 
a

a *= 2 
a
a /= 2 
a

"""
문자(''), 문자열(" ") : string
"""
a = "1"
print(a)

a = """
     Life is too short. 
     You need Python
     Life is too short. 
     You need Python 
    """

a = '"Python is easy" he says.'
print(a)


# 역슬래시  escape charcter
a = "he's diamond"
print(a)

a = 'he\'s diamond'
print(a)
a = 'he\\s diamond'
print(a)
a = 'he\ns diamond'
print(a)


a = "Life is too short. \nYou need Python"
print(a)

a = "Life is too short. \t\t\tYou need Python"
print(a)


a = '100' 
b = '10'

a + b : 이어붙이기  concatenate (concat)
a - b 
a * b
a / b

a = "Hello"
b = "Good morning"
a + b 
a * 10

print("="*30)
print("\t\t안녕하세요.")
print("================================")

a = "Hello"
len(a)
length <- long

# indexing 인덱싱
a = "Good morning"
len(a)

a[0]+a[1]+a[2]+a[3]

a[-1]
a[-2]


"Good"을 indexing으로 출력해 봅시다.

# slicing 슬라이싱
a[0:4] 
a[5: ]  # 'morning'
a[ :4] 
a[ : ]
a[-7:]   # 'morning'


a = "20260312shiny"
print(a[:4])  # 2026
print(a[4:8]) # 0312
print(a[8:])  # shiny


변수 
variable
varios

a = "I ate 3 apples. So I have sicked two days"
print(a)

numbers = 3
days = "two"
# 방법1
a = "I ate  %d apples. So I have sicked %s days" %(numbers, days)
print(a)
# 방법2 formatting 포맷팅
a = "I ate  {} apples. So I have sicked {} days".format(numbers, days) 
a = "I ate  {1} apples. So I have sicked {0} days".format(numbers, days) 
a = "I ate  {0}{1} apples. So I have sicked {0} days".format(numbers, days) 
print(a)
# 방법3  f-string
numbers = 3
days = "two"
a = f"I ate  {numbers} {days}apples. So I have sicked {numbers} days"
print(a) 
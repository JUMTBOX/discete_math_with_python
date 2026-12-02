import datetime

day1 = datetime.date(2025, 12, 2)
day2 = datetime.date(2026, 12, 2)

print(day2 - day1)
# 0-월, 1-화, 2-수, 3-목, 4-금, 5-토, 6-일
print(day2.weekday())
# 월요일이 1부터 시작하게 하려면
print(day2.isoweekday())

# =============================================================
import time

t1 = time.time()
print(t1)

t2 = time.localtime(t1)
print(t2)

t3 = time.asctime(t2)
print(t3)
print(time.ctime())

# 현재 설정된 지역에 기반한 날짜 출력 (MM/dd/yy)
t4 = time.strftime("%x", t2)
print(t4)

# 날짜와 시간 출력
print(time.strftime("%c", t2))

# =============================================================
import math

# 최대 공약수 구하기 (Python 3.5 ~)
gcd = math.gcd(60,100,80)
print(gcd)

# 최소 공배수 구하기 (Python 3.9 ~)
lcm = math.lcm(15,25)
print(lcm)

# =============================================================
import random

# try-except 문

"""
1. try-except만 쓰는 방법

try:
    ...
except:
    ...

오류의 종류에 상관없이 오류가 발생하면 except 블록을 수행한다    
"""


"""
2. 발생 오류만 포함한 except문

try:
    ...
except 발생오류:
    ...

오류가 발생했을 때 except문에 지정한 오류와 동일한 오류일 경우에만 except 블록을 수행한다        
"""


"""
3. 발생 오류와 오류 변수까지 포함한 except문

try:
    ...
except 발생오류 as 오류변수:
    ...

2의 경우에서 오류의 내용까지 알고 싶을 때 사용한다
"""

"""
2개 이상의 오류를 동일하게 처리하기

try:
    a = [1,2]
    print(a[3])
exception (ZeroDivisionError, IndexError) as e:
    print(e)    
"""

# try-else 문

"""
try:
    ...
except [발생오류 [as 오류변수]]:
    ...
else:  # 오류가 없을 경우에만 수행
    ...

else 절에 넣은 코드는 except의 대상이 되지 않는다
try 블록에서 발생할 수 있는 오류만 정확히 잡고, 
나머지 코드에서 발생하는 의도치 않은 오류가 except에 잡히는 것을 방지할 수 있다
"""
try:
    age = int(input("나이를 입력하세요: "))
except:
    print("입력이 정확하지 않습니다.")
else:
    if age <= 18:
        print("미성년자는 출입이 불가합니다.")
    else:
        print("환영합니다.")

"""
진행 중 일부 오류가 발생해도 중단하지 않고 계속하기 ===> except절 내부에서 continue
오류를 완전히 무시하기  ===> except절 내부에서 pass
"""
"""
오류 일부러 발생시키기  ===> raise [에러타입]
"""

"""
사용자 정의 에러 만들기
"""
class MyError(Exception):
    def __str__(self):
        return "허용되지 않는 별명입니다."
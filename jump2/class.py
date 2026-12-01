"""
def __init__():         ===> 생성자
class B(A):             ===> A클래스를 상속한 B
class Family:
    lastName = "김"     ===> 클래스 변수 선언

클래스변수는 `객체변수`와 달리 클래스로 만든 모든 객체에 공유 된다
"""

class Calculator:
    def __init__(self, input):
        if(input):
            self.result = input
        else: self.result = 0

    def add(self, num):
        self.result += num
        return self.result

    def sub(self, num):
        self.result -= num
        return self.result


cal1 = Calculator(None)
print(cal1.result)

cal2 = Calculator(5)
print(cal2.result)

class FourCalculator:
    def __init__(self):
        pass

    def setData(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

cal3 = FourCalculator()
cal3.setData(1,2)

print(cal3.num1, cal3.num2)

FourCalculator.setData(cal3, 5,10)
print(cal3.num1, cal3.num2)
"""
import는 현재 디렉터리에 있는 파일이나 파이썬 라이브러리가 저장된 디렉터리에 있는 모듈만 불러올 수 있다.

import 모듈_이름
from 모듈_이름 import 모듈_함수1, 모듈_함수2
from 모듈_이름 import * 
"""

"""
if __name__ == "__main__": 의 의미

__name__은 현재 모듈(파일)의 이름을 담고 있는 내장 변수
현재 파일이 프로그램의 시작점(최상위 실행 환경)임을 의미

함수 객체나 클래스 객체에도 `__name__` 속성이 존재하여 정의된 이름을 문자열로 반환한다
"""

"""
<<다른 디렉터리에 있는 모듈 불러오기>>
"""
import sys

print(sys.path)

# sys.path.append로 모듈이 존재하는 디렉토리 경로를 추가
sys.path.append("C:/Users/Administrator/Desktop/discrete_math_with_python.git/jump2/myMod")

print(sys.path)

import modT

modT.modTest() # sys.path 추가 성공!


"""
<<PYTHONPATH 환경 변수 사용하기>>

> set PYTHONPATH=C:/Users/Administrator/Desktop/discrete_math_with_python.git/jump2/myMod
"""
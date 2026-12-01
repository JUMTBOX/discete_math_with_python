"""
set PYTHONPATH=C:/Users/Administrator/Desktop/discrete_math_with_python.git/jump2
or 
sys.path.append('C:/Users/Administrator/Desktop/discrete_math_with_python.git/jump2')
"""

import sys

sys.path.append('C:/Users/Administrator/Desktop/discrete_math_with_python.git/jump2')

from myPackage.sound.echo import echo_test

echo_test()

from myPackage.graphic.render import render_test

render_test()

"""
__init__.py     ===> 해당 디렉터리가 파이썬 패키지임을 알려주고, 패키지를 불러올 때 초기 설정을 수행하는 파일

하위 모듈에 있는 함수나 클래스를 이 파일에서 미리 불러오면, 사용자가 패키지를 쓸때 긴 경로를 입력하지 않아도 된다

python 3.3 버전부터는 __init__.py 파일이 없어도 패키지로 인식한다. 
하지만 __init__.py 파일을 생성하는 것이 파이썬 커뮤니티의 일반적인 관례이므로 항상 만들어 주는 것이 좋다.
"""
import myPackage

myPackage.print_version_info()

# __init__.py 파일에 패키지 내의 다른 모듈을 미리 import하면 패키지 사용 시 간편하게 접근할 수 있다
myPackage.render_test()
myPackage.echo_test()

"""
__init__.py 파일에 패키지를 처음 불러올 때 실행할 코드를 작성할 수 있다
예를 들어 데이터베이스 연결이나 설정 파일 로드 같은 작업을 수행할 수 있다

패키지 초기화 코드는 패키지를 처음 import 할 때 실행된다
물론, 하위 모듈의 함수를 import할 경우에도 실행된다
단, 초기화 코드는 한 번 실행된 후에는 다시 import해도 실행되지 않는다
예를 들어 myPackage 패키지를 import한 후 하위 모듈을 다시 import해도 초기화 코드는 처음 한 번만 실행된다
"""

"""
디렉터리(패키지)에서 *를 사용하여 import하면 파이썬은 해당 디렉터리 안에 어떤 모듈을 가져와야 할지 스스로 판단하지 못한다 
그래서 __all__ 변수를 사용하여 "이 디렉터리에서 *로 import할 때 가져올 모듈 목록"을 직접 알려줘야 한다.
"""

print("=" * 50)
print(" ")
myPackage.render_test()
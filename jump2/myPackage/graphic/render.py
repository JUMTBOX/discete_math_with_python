
# 전체 경로 import
# from myPackage.sound.echo import echo_test 

# 상대 경로 import
from ..sound.echo import echo_test

def render_test():
    print("render")
    echo_test()
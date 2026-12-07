"""부록 A-2.6 코드 읽기 표기: 본문 예제 모음.

실행: python docs\\appendix-a2\\a2_06_reading_syntax.py
example_NN()은 가장 작은 예, mistake_NN()은 자주 하는 실수,
practice_NN()은 직접 해 보기 정답, quiz_NN()은 확인 문제 정답이다.
오류가 나는 예제는 주석으로 두었다. 주석을 풀면 오류를 볼 수 있다.
"""

def example_01():
    """타입 힌트: 값의 종류를 알리는 표시"""
    def pad(text: str, width: int) -> str:
        return text.ljust(width)
    print(pad("slack", 8) + "|")
    print(pad.__annotations__)


def mistake_01():
    """자주 하는 실수"""
    def double(x: int) -> int:
        return x * 2
    print(double("ab"))


def practice_01():
    """직접 해 보기 정답"""
    def fail_ratio(bad: int, dies: int) -> float:
        return bad / dies
    print(fail_ratio.__annotations__)


def example_02():
    """데코레이터: 정의 위에 덧씌우는 @"""
    def shout(func):
        def wrapper():
            print("시작")
            func()
            print("끝")
        return wrapper
    @shout
    def check():
        print("점검 중")
    check()


def mistake_02():
    """자주 하는 실수"""
    # def shout(func):
    #     return func
    # @shout()
    # def check():
    #     print("점검 중")
    pass


def practice_02():
    """직접 해 보기 정답"""
    def shout(func):
        def wrapper():
            print("시작")
            func()
            print("끝")
        return wrapper
    @shout
    def done():
        print("완료")
    done()


def example_03():
    """클래스와 상속 표기: 설계도와 파생 설계도"""
    class Die:
        def __init__(self, x, y):
            self.x = x
            self.y = y
        def label(self):
            return f"({self.x}, {self.y})"
    d = Die(3, 7)
    print(d.x, d.label())
    class RiskyDie(Die):
        def label(self):
            return "위험 " + super().label()
    r = RiskyDie(1, 2)
    print(r.label())


def mistake_03():
    """자주 하는 실수"""
    # class Die:
    #     def label():
    #         return "die"
    # print(Die().label())
    pass


def practice_03():
    """직접 해 보기 정답"""
    class Wafer:
        def __init__(self, lot_id, wafer_id):
            self.lot_id = lot_id
            self.wafer_id = wafer_id
        def key(self):
            return (self.lot_id, self.wafer_id)
    print(Wafer("LOT_00", "W_03").key())


def quiz_01():
    """확인 문제 1: 출력 맞히기"""
    def f(x: int) -> int:
        return x + 1
    print(f("a" if False else 4))


def quiz_02():
    """확인 문제 2: 출력 맞히기"""
    class A:
        def hi(self):
            return "A"
    class B(A):
        pass
    print(B().hi())


def quiz_03():
    """확인 문제 3: 출력 맞히기"""
    def deco(func):
        def w():
            return "[" + func() + "]"
        return w
    @deco
    def name():
        return "slack"
    print(name())


def quiz_04():
    """확인 문제 4: 오류 고치기(고친 코드)"""
    class Die:
        def label(self):
            return "die"
    print(Die().label())


def quiz_05():
    """확인 문제 5: 오류 고치기(고친 코드)"""
    def is_risky(slack: float) -> bool:
        return slack < 0.05
    print(is_risky(0.03))


def quiz_06():
    """확인 문제 6: 빈칸 채우기 정답"""
    class Die:
        def __init__(self, x, y):
            self.x = x
            self.y = y
        def label(self):
            return f"({self.x}, {self.y})"
    class RiskyDie(Die):
        def label(self):
            return "위험 " + super().label()
    print(RiskyDie(1, 2).label())


def quiz_07():
    """확인 문제 7: 교재 한 줄 읽어 보기"""
    def parse_line(line: str) -> dict | None:
        return {"a": 1} if line else None
    print(parse_line("x"), parse_line(""))


def quiz_08():
    """확인 문제 8: 교재 한 줄 읽어 보기"""
    class Base:
        kind = "공통"
    class V4(Base):
        pass
    print(V4.kind)


if __name__ == "__main__":
    print("--- example_01 ---"); example_01()
    print("--- mistake_01 ---"); mistake_01()
    print("--- practice_01 ---"); practice_01()
    print("--- example_02 ---"); example_02()
    print("--- mistake_02 ---"); mistake_02()
    print("--- practice_02 ---"); practice_02()
    print("--- example_03 ---"); example_03()
    print("--- mistake_03 ---"); mistake_03()
    print("--- practice_03 ---"); practice_03()
    print("--- quiz_01 ---"); quiz_01()
    print("--- quiz_02 ---"); quiz_02()
    print("--- quiz_03 ---"); quiz_03()
    print("--- quiz_04 ---"); quiz_04()
    print("--- quiz_05 ---"); quiz_05()
    print("--- quiz_06 ---"); quiz_06()
    print("--- quiz_07 ---"); quiz_07()
    print("--- quiz_08 ---"); quiz_08()

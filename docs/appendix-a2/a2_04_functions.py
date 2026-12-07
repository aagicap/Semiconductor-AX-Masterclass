"""부록 A-2.4 함수: 본문 예제 모음.

실행: python docs\\appendix-a2\\a2_04_functions.py
example_NN()은 가장 작은 예, mistake_NN()은 자주 하는 실수,
practice_NN()은 직접 해 보기 정답, quiz_NN()은 확인 문제 정답이다.
오류가 나는 예제는 주석으로 두었다. 주석을 풀면 오류를 볼 수 있다.
"""

def example_01():
    """함수 정의와 반환: 투입구와 출력 트레이"""
    def is_risky(slack, threshold):
        return slack < threshold
    print(is_risky(0.03, 0.05))
    print(is_risky(0.12, 0.05))
    def describe(lot, bad):
        text = f"{lot}: 불량 {bad}개"
        return text
    message = describe("LOT_03", 12)
    print(message)


def mistake_01():
    """자주 하는 실수"""
    def add(a, b):
        a + b
    print(add(1, 2))


def practice_01():
    """직접 해 보기 정답"""
    def fail_ratio(bad, dies):
        return bad / dies
    print(fail_ratio(12, 100))


def example_02():
    """기본값과 키워드 인자: 이름으로 꽂기"""
    def fail_ratio(bad, dies=100, percent=False):
        ratio = bad / dies
        if percent:
            return ratio * 100
        return ratio
    print(fail_ratio(12))
    print(fail_ratio(12, dies=50))
    print(fail_ratio(12, percent=True))


def mistake_02():
    """자주 하는 실수"""
    # def f(dies=100, bad):
    #     return bad / dies
    pass


def practice_02():
    """직접 해 보기 정답"""
    def fail_ratio(bad, dies=100, percent=False):
        ratio = bad / dies
        if percent:
            return ratio * 100
        return ratio
    print(fail_ratio(7, dies=70))
    print(fail_ratio(7, dies=70, percent=True))


def example_03():
    """딕셔너리를 풀어 넘기기: **"""
    def make_label(lot_id, wafer_id):
        return f"{lot_id}/{wafer_id}"
    record = {"lot_id": "LOT_00", "wafer_id": "W_03"}
    print(make_label(**record))
    print(make_label(lot_id="LOT_00", wafer_id="W_03"))


def mistake_03():
    """자주 하는 실수"""
    # def make_label(lot_id, wafer_id):
    #     return f"{lot_id}/{wafer_id}"
    # record = {"lot_id": "LOT_00", "wafer_id": "W_03", "slack": 0.03}
    # print(make_label(**record))
    pass


def practice_03():
    """직접 해 보기 정답"""
    def make_label(lot_id, wafer_id):
        return f"{lot_id}/{wafer_id}"
    rec = {"lot_id": "LOT_05", "wafer_id": "W_01"}
    print(make_label(**rec))


def example_04():
    """lambda: 이름 없는 한 줄 함수"""
    below = lambda value: value < 0.05
    print(below(0.03), below(0.12))
    slacks = [0.178, 0.032, -0.021]
    print(sorted(slacks, key=lambda s: abs(s)))


def mistake_04():
    """자주 하는 실수"""
    # slacks = [0.178, 0.032, -0.021]
    # print(sorted(slacks, key=abs(s)))
    pass


def practice_04():
    """직접 해 보기 정답"""
    to_mv = lambda v: v * 1000
    print(to_mv(1.2))


def quiz_01():
    """확인 문제 1: 출력 맞히기"""
    def double(x):
        return x * 2
    print(double(21))


def quiz_02():
    """확인 문제 2: 출력 맞히기"""
    def f(a, b=10):
        return a + b
    print(f(1), f(1, 2), f(1, b=3))


def quiz_03():
    """확인 문제 3: 출력 맞히기"""
    def g(x):
        y = x + 1
    g(5)
    print(g(5))


def quiz_04():
    """확인 문제 4: 오류 고치기(고친 코드)"""
    def add(a, b):
        return a + b
    print(add(1, 2))


def quiz_05():
    """확인 문제 5: 오류 고치기(고친 코드)"""
    def half(x):
        return x / 2
    print(half(10))


def quiz_06():
    """확인 문제 6: 빈칸 채우기 정답"""
    def percent(bad, dies):
        return bad / dies * 100
    print(percent(12, 100))


def quiz_07():
    """확인 문제 7: 교재 한 줄 읽어 보기"""
    def make(x, y):
        return (x, y)
    rec = {"x": 3, "y": 7}
    print(make(**rec))


def quiz_08():
    """확인 문제 8: 교재 한 줄 읽어 보기"""
    limit = 0.05
    check = lambda value: value < limit
    print(check(0.03), check(0.2))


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
    print("--- example_04 ---"); example_04()
    print("--- mistake_04 ---"); mistake_04()
    print("--- practice_04 ---"); practice_04()
    print("--- quiz_01 ---"); quiz_01()
    print("--- quiz_02 ---"); quiz_02()
    print("--- quiz_03 ---"); quiz_03()
    print("--- quiz_04 ---"); quiz_04()
    print("--- quiz_05 ---"); quiz_05()
    print("--- quiz_06 ---"); quiz_06()
    print("--- quiz_07 ---"); quiz_07()
    print("--- quiz_08 ---"); quiz_08()

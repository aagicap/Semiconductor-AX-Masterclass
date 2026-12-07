"""부록 A-2.1 값·연산과 출력: 본문 예제 모음.

실행: python docs\appendix-a2\a2_01_values_output.py
항목마다 example_NN()이 본문 예제, practice_NN()이 직접 해 보기 정답이다.
오류가 나는 예제는 주석으로 두었다. 주석을 풀면 오류를 볼 수 있다.
"""

def example_01():
    """변수와 대입: 값에 이름표 붙이기"""
    voltage = 1.2
    status = "PASS"
    print(voltage)
    print(status)
    voltage = 1.1
    print(voltage)


def mistake_01():
    """자주 하는 실수(오류 예제, 주석 처리)"""
    # voltage = 1.2
    pass
    # print(voltag)


def practice_01():
    """직접 해 보기 정답"""
    temp = 70
    print(temp)
    temp = 75
    print(temp)


def example_02():
    """값의 종류: 숫자, 글자, 참·거짓, 없음"""
    dies = 100
    slack = -0.124
    lot = "LOT_00"
    passed = True
    note = None
    print(type(dies), type(slack))
    print(type(lot), type(passed), type(note))
    print(5 + 3, "5" + "3")
    print(int("100") + 1)


def mistake_02():
    """자주 하는 실수(오류 예제, 주석 처리)"""
    pass
    # print("slack: " + 0.05)


def practice_02():
    """직접 해 보기 정답"""
    print(type(10), type("10"), type(10.0), type(False))


def example_03():
    """출력과 f-문자열: 값을 글 속에 끼워 넣기"""
    voltage = 1.2
    lot = "LOT_09"
    print("전압", voltage)
    print(f"{lot}의 전압은 {voltage}V")
    mb = 3.14159
    print(f"크기 {mb:.2f} MB")
    dies = 5000
    print(f"다이 {dies:,}개, 불량률 {0.12:.1%}")


def mistake_03():
    """자주 하는 실수"""
    lot = "LOT_09"
    print("{lot}")


def practice_03():
    """직접 해 보기 정답"""
    lot = "LOT_03"
    dies = 100
    print(f"{lot}: 다이 {dies}개")


def example_04():
    """산술 연산: 계산과 몫·나머지"""
    dies = 437
    per_wafer = 100
    print(dies / per_wafer)
    print(dies // per_wafer)
    print(dies % per_wafer)
    print(2 ** 3)
    print(1 + 2 * 3, (1 + 2) * 3)
    print(100 / 10, 100 // 10)


def mistake_04():
    """자주 하는 실수"""
    print(-5 // 2, 5.0 // 2, 7 % 3)


def practice_04():
    """직접 해 보기 정답"""
    dies = 5037
    print(dies // 100, dies % 100)


def example_05():
    """비교와 논리 연산: 참·거짓 판정"""
    slack = 0.03
    threshold = 0.05
    print(slack < threshold)
    print(slack == 0.03)
    print(slack >= 0 and slack < threshold)
    print(0 <= slack < threshold)
    print(not (slack < 0))
    print(slack < 0 or slack > 1)


def mistake_05():
    """자주 하는 실수"""
    print(0.1 + 0.2)
    print(0.1 + 0.2 == 0.3)


def practice_05():
    """직접 해 보기 정답"""
    v = 1.2
    print(1.1 <= v <= 1.3)
    v = 1.4
    print(1.1 <= v <= 1.3)


def example_06():
    """참·거짓으로 읽히는 값과 None"""
    print(bool(0), bool(0.0), bool(""), bool([]))
    print(bool(1), bool(-0.124), bool("PASS"), bool([65.2]))
    slack = 0.0
    missing = None
    print(bool(slack), slack is not None)
    print(bool(missing), missing is not None)


def mistake_06():
    """자주 하는 실수"""
    slack = -0.0
    print(bool(slack), slack is None)


def practice_06():
    """직접 해 보기 정답"""
    print(bool(0.0), bool("PASS"), bool(None))


def final_problem_old():
    """마무리 문제: 웨이퍼 한 장 요약하기"""
    dies = 100
    bad = 12
    ratio = bad / dies
    print(f"불량 {bad}개 / 전체 {dies}개")
    print(f"불량률 {ratio:.1%}")
    print(ratio > 0.2)


def quiz_01():
    """확인 문제 1: 출력 맞히기(정답 5 3)"""
    a = 3
    b = a
    a = 5
    print(a, b)


def quiz_02():
    """확인 문제 2: 출력 맞히기(정답 2 37 2.37)"""
    dies = 237
    print(dies // 100, dies % 100, dies / 100)


def quiz_03():
    """확인 문제 3: 출력 맞히기(정답 True False False)"""
    slack = 0.12
    print(slack > 0, slack > 0 and slack < 0.1, not slack)


def quiz_04():
    """확인 문제 4: 오류 고치기. 고치기 전 코드는 주석으로 둔다."""
    lot = "LOT_00"
    # print(Lot)   # NameError: 대소문자가 다르다
    print(lot)


def quiz_05():
    """확인 문제 5: 오류 고치기. 고치기 전 코드는 주석으로 둔다."""
    temp = 85
    # print("온도: " + temp)   # TypeError: str과 int는 +로 이을 수 없다
    print(f"온도: {temp}")


def quiz_06():
    """확인 문제 6: 빈칸 채우기 정답"""
    dies = 100
    bad = 12
    ratio = bad / dies
    print(f"불량 {bad}개 / 전체 {dies}개")
    print(ratio > 0.2)


def quiz_07():
    """확인 문제 7: 교재 한 줄 읽어 보기(정답 2500)"""
    len_df = 5000
    half = len_df // 2
    print(half)


def quiz_08():
    """확인 문제 8: 교재 한 줄 읽어 보기(정답 3.00 MB)"""
    size = 3145728
    mb = size / (1024 ** 2)
    print(f"{mb:.2f} MB")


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
    print("--- example_05 ---"); example_05()
    print("--- mistake_05 ---"); mistake_05()
    print("--- practice_05 ---"); practice_05()
    print("--- example_06 ---"); example_06()
    print("--- mistake_06 ---"); mistake_06()
    print("--- practice_06 ---"); practice_06()
    print("--- quiz_01 ---"); quiz_01()
    print("--- quiz_02 ---"); quiz_02()
    print("--- quiz_03 ---"); quiz_03()
    print("--- quiz_04 ---"); quiz_04()
    print("--- quiz_05 ---"); quiz_05()
    print("--- quiz_06 ---"); quiz_06()
    print("--- quiz_07 ---"); quiz_07()
    print("--- quiz_08 ---"); quiz_08()

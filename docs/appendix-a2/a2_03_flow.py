"""부록 A-2.3 흐름 제어: 본문 예제 모음.

실행: python docs\\appendix-a2\\a2_03_flow.py
example_NN()은 가장 작은 예, mistake_NN()은 자주 하는 실수,
practice_NN()은 직접 해 보기 정답, quiz_NN()은 확인 문제 정답이다.
오류가 나는 예제는 주석으로 두었다. 주석을 풀면 오류를 볼 수 있다.
"""

def example_01():
    """조건문 if: 갈림길에서 고르기"""
    slack = 0.03
    threshold = 0.05
    if slack < 0:
        print("불량")
    elif slack < threshold:
        print("위험")
    else:
        print("정상")
    print("판정 끝")


def mistake_01():
    """자주 하는 실수"""
    # slack = 0.03
    # if slack < 0:
    # print("불량")
    pass


def practice_01():
    """직접 해 보기 정답"""
    pressure = 17.2
    if 13.5 <= pressure <= 16.5:
        print("범위 안")
    else:
        print("범위 밖")


def example_02():
    """조건 표현식: 한 줄로 고르기"""
    slack = -0.02
    label = "불량" if slack < 0 else "정상"
    print(label)
    found = True
    print("발견" if found else "없음")


def mistake_02():
    """자주 하는 실수"""
    # slack = 0.1
    # label = "불량" if slack < 0
    pass


def practice_02():
    """직접 해 보기 정답"""
    loaded = False
    print("성공" if loaded else "건너뜀")


def example_03():
    """반복문 for: 하나씩 꺼내 같은 일 하기"""
    bad = [3, 0, 5]
    for b in bad:
        print("불량", b)
    total = 0
    for b in bad:
        total = total + b
    print("합계", total)
    for i in range(3):
        print(i)
    print(list(range(2, 5)))


def mistake_03():
    """자주 하는 실수"""
    print(list(range(3)))


def practice_03():
    """직접 해 보기 정답"""
    dies = [100, 100, 100, 50]
    total = 0
    for d in dies:
        total = total + d
    print(total)


def example_04():
    """반복 제어: continue와 break"""
    slacks = [0.178, 0.032, None, -0.021, 0.090]
    for s in slacks:
        if s is None:
            continue
        if s < 0:
            print("음수 발견", s)
            break
        print("정상", s)


def mistake_04():
    """자주 하는 실수"""
    # s = None
    # print(s < 0)
    pass


def practice_04():
    """직접 해 보기 정답"""
    values = [0.12, None, 0.04, 0.02]
    for v in values:
        if v is None:
            continue
        if v < 0.05:
            print(v)
            break


def example_05():
    """예외 처리 try와 except: 오류를 받아 내기"""
    values = ["0.12", "N/A", "0.05"]
    for text in values:
        try:
            print(float(text) * 2)
        except ValueError:
            print("숫자가 아님", text)


def mistake_05():
    """자주 하는 실수"""
    # print(float("N/A"))
    pass


def practice_05():
    """직접 해 보기 정답"""
    items = ["10", "x", "30"]
    total = 0
    for t in items:
        try:
            total = total + int(t)
        except ValueError:
            continue
    print(total)


def example_06():
    """오류 일으키기 raise"""
    try:
        raise ValueError("슬랙 값이 없다")
    except ValueError as err:
        print("잡았다:", err)


def mistake_06():
    """자주 하는 실수"""
    values = ["0.12", "x"]
    total = 0
    for v in values:
        try:
            total = total + float(v)
        except ValueError:
            pass
    print(total)


def practice_06():
    """직접 해 보기 정답"""
    dies = -5
    try:
        if dies < 0:
            raise ValueError("다이 수는 0 이상이어야 한다")
    except ValueError as err:
        print(err)


def quiz_01():
    """확인 문제 1: 출력 맞히기"""
    x = 5
    if x > 10:
        print("A")
    elif x > 3:
        print("B")
    else:
        print("C")


def quiz_02():
    """확인 문제 2: 출력 맞히기"""
    total = 0
    for n in range(4):
        total = total + n
    print(total)


def quiz_03():
    """확인 문제 3: 출력 맞히기"""
    for v in [1, 2, 3, 4]:
        if v == 2:
            continue
        if v == 4:
            break
        print(v)


def quiz_04():
    """확인 문제 4: 오류 고치기(고친 코드)"""
    x = 3
    if x > 2:
        print("크다")


def quiz_05():
    """확인 문제 5: 오류 고치기(고친 코드)"""
    for t in ["1", "a"]:
        try:
            print(int(t))
        except ValueError:
            print("숫자가 아님", t)


def quiz_06():
    """확인 문제 6: 빈칸 채우기 정답"""
    values = [0.1, None, 0.2]
    total = 0
    for v in values:
        if v is None:
            continue
        total = total + v
    print(round(total, 1))


def quiz_07():
    """확인 문제 7: 교재 한 줄 읽어 보기"""
    loaded = True
    print(f"파일 적재: {'성공' if loaded else '건너뜀'}")


def quiz_08():
    """확인 문제 8: 교재 한 줄 읽어 보기"""
    lines = ["# LOT_00", "a 1", "b 2"]
    for line in lines:
        if line.startswith("#"):
            continue
        print(line)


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

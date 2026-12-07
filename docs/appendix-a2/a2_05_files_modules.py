"""부록 A-2.5 파일과 모듈: 본문 예제 모음.

실행: python docs\\appendix-a2\\a2_05_files_modules.py
example_NN()은 가장 작은 예, mistake_NN()은 자주 하는 실수,
practice_NN()은 직접 해 보기 정답, quiz_NN()은 확인 문제 정답이다.
오류가 나는 예제는 주석으로 두었다. 주석을 풀면 오류를 볼 수 있다.
"""

def example_01():
    """with 문: 열었으면 알아서 닫기"""
    with open("sample_log.txt", "w", encoding="utf-8") as f:
        f.write("LOT_00 W_00 0.031\n")
        f.write("LOT_00 W_01 0.120\n")
    with open("sample_log.txt", encoding="utf-8") as f:
        for line in f:
            print(line.strip())
    print(f.closed)


def mistake_01():
    """자주 하는 실수"""
    # with open("no_such.txt", encoding="utf-8") as f:
    #     print(f.read())
    pass


def practice_01():
    """직접 해 보기 정답"""
    with open("note.txt", "w", encoding="utf-8") as f:
        f.write("PASS\n")
    with open("note.txt", encoding="utf-8") as f:
        print(f.read().strip())


def example_02():
    """import와 모듈: 서가에서 도구 꺼내 오기"""
    import math
    from math import sqrt
    import math as m
    print(math.sqrt(16), sqrt(25), m.pi)


def mistake_02():
    """자주 하는 실수"""
    # import maths
    pass


def practice_02():
    """직접 해 보기 정답"""
    import statistics
    print(statistics.mean([0.12, 0.08, 0.10]))


def example_03():
    """if __name__ == "__main__": 직접 켤 때만 돌기"""
    print(__name__)
    if __name__ == "__main__":
        print("직접 실행됨")
    import math
    print(math.__name__)


def mistake_03():
    """자주 하는 실수"""
    # if __name__ = "__main__":
    #     print("시작")
    pass


def practice_03():
    """직접 해 보기 정답"""
    def report():
        print("점검 끝")
    if __name__ == "__main__":
        report()


def example_04():
    """실행할 때 값 넘기기: sys.argv"""
    argv = ["ch03_01.py", "data/parsed_stale"]
    print(len(argv))
    target = argv[1] if len(argv) > 1 else "data/parsed"
    print(target)
    argv = ["ch03_01.py"]
    target = argv[1] if len(argv) > 1 else "data/parsed"
    print(target)


def mistake_04():
    """자주 하는 실수"""
    # argv = ["ch03_01.py"]
    # print(argv[1])
    pass


def practice_04():
    """직접 해 보기 정답"""
    argv = ["run.py", "LOT_03"]
    lot = argv[1] if len(argv) > 1 else "LOT_00"
    print(lot)


def quiz_01():
    """확인 문제 1: 출력 맞히기"""
    import math
    print(math.sqrt(9), math.floor(2.7))


def quiz_02():
    """확인 문제 2: 출력 맞히기"""
    import math as m
    print(m.ceil(2.1))


def quiz_03():
    """확인 문제 3: 출력 맞히기"""
    argv = ["run.py"]
    print(argv[1] if len(argv) > 1 else "기본")


def quiz_04():
    """확인 문제 4: 오류 고치기(고친 코드)"""
    with open("a_fix.txt", "w", encoding="utf-8") as f:
        f.write("x")
    print("저장됨")


def quiz_05():
    """확인 문제 5: 오류 고치기(고친 코드)"""
    import math
    print(math.sqrt(16))


def quiz_06():
    """확인 문제 6: 빈칸 채우기 정답"""
    def report():
        print("점검 끝")
    if __name__ == "__main__":
        report()


def quiz_07():
    """확인 문제 7: 교재 한 줄 읽어 보기"""
    with open("two_lines.txt", "w", encoding="utf-8") as f:
        f.write("a\nb\n")
    with open("two_lines.txt", encoding="utf-8") as stream:
        for line in stream:
            print(line.strip())


def quiz_08():
    """확인 문제 8: 교재 한 줄 읽어 보기"""
    import math as m
    print(m.sqrt(4))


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

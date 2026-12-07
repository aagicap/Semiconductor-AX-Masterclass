"""부록 A-2.2 자료 구조: 본문 예제 모음.

실행: python docs\\appendix-a2\\a2_02_collections.py
example_NN()은 가장 작은 예, mistake_NN()은 자주 하는 실수,
practice_NN()은 직접 해 보기 정답, quiz_NN()은 확인 문제 정답이다.
오류가 나는 예제는 주석으로 두었다. 주석을 풀면 오류를 볼 수 있다.
"""

def example_01():
    """리스트: 순서가 있는 묶음"""
    slacks = [0.178, 0.032, -0.021]
    print(slacks)
    print(slacks[0], slacks[2], slacks[-1])
    slacks.append(0.090)
    print(len(slacks))
    slacks[1] = 0.050
    print(slacks)
    print(slacks[1:3])


def mistake_01():
    """자주 하는 실수"""
    # slacks = [0.178, 0.032, -0.021]
    # print(slacks[3])
    pass


def practice_01():
    """직접 해 보기 정답"""
    temps = [72.5, 74.0, 79.5, 83.2]
    print(temps[-1], len(temps))
    temps.append(85.0)
    print(len(temps))


def example_02():
    """튜플: 바꿀 수 없는 묶음"""
    key = ("LOT_00", "W_03")
    print(key[0], key[1])
    lot, wafer = key
    print(lot, wafer)
    pair = 4998, 2
    body, head = pair
    print(body, head)


def mistake_02():
    """자주 하는 실수"""
    # key = ("LOT_00", "W_03")
    # key[0] = "LOT_01"
    pass


def practice_02():
    """직접 해 보기 정답"""
    size = (10, 10)
    cols, rows = size
    print(cols * rows)


def example_03():
    """집합: 중복 없이 모으기"""
    seen = {("LOT_00", "W_00"), ("LOT_00", "W_01"), ("LOT_00", "W_00")}
    risky = {("LOT_00", "W_01"), ("LOT_01", "W_02")}
    print(len(seen))
    print(sorted(seen & risky), sorted(risky - seen))
    print(("LOT_01", "W_02") in risky)


def mistake_03():
    """자주 하는 실수"""
    print(type({}), type(set()))


def practice_03():
    """직접 해 보기 정답"""
    a = {"W_00", "W_01", "W_02"}
    b = {"W_01", "W_03"}
    print(sorted(a & b), sorted(a - b), len(a | b))


def example_04():
    """딕셔너리: 이름으로 꺼내는 서랍"""
    record = {"lot_id": "LOT_00", "worst_slack": 0.032}
    print(record["worst_slack"])
    record["leakage_power"] = 65.2
    print(len(record), list(record))
    print(record.get("temp"))
    print(record.get("temp", "없음"))
    print("lot_id" in record)


def mistake_04():
    """자주 하는 실수"""
    # record = {"lot_id": "LOT_00", "worst_slack": 0.032}
    # print(record["worst_slak"])
    pass


def practice_04():
    """직접 해 보기 정답"""
    die = {"x": 3, "y": 7}
    print(die["x"], die.get("z", 0))
    die["slack"] = 0.04
    print(die)


def example_05():
    """내포 표기: 한 줄로 거르고 바꾸기"""
    records = [
        {"wafer_id": "W_00", "worst_slack": 0.031},
        {"wafer_id": "W_01", "worst_slack": 0.120},
        {"wafer_id": "W_00", "worst_slack": 0.020},
    ]
    slacks = [r["worst_slack"] for r in records]
    risky = [r["wafer_id"] for r in records if r["worst_slack"] < 0.05]
    by_wafer = {r["wafer_id"]: r["worst_slack"] for r in records}
    print(slacks)
    print(risky)
    print(by_wafer)


def mistake_05():
    """자주 하는 실수"""
    pairs = [("W_00", 0.031), ("W_01", 0.12), ("W_00", 0.02)]
    print({k: v for k, v in pairs})


def practice_05():
    """직접 해 보기 정답"""
    values = [0.178, 0.032, -0.021, 0.090]
    print([v for v in values if v < 0.05])


def example_06():
    """같은 값인가, 같은 대상인가: == 와 is"""
    a = [0.1, 0.2]
    b = [0.1, 0.2]
    c = a
    print(a == b, a is b, a is c)
    c.append(0.3)
    print(a)
    print(b)


def mistake_06():
    """자주 하는 실수"""
    original = [0.1, 0.2]
    backup = original
    backup.append(9.9)
    print(original)


def practice_06():
    """직접 해 보기 정답"""
    p = [5, 6]
    q = p.copy()
    q.append(7)
    print(p, q)


def quiz_01():
    """확인 문제 1: 출력 맞히기"""
    values = [10, 20, 30]
    print(values[1], values[-1], len(values))


def quiz_02():
    """확인 문제 2: 출력 맞히기"""
    d = {"lot": "LOT_00", "dies": 100}
    print(d["dies"], d.get("bad", 0))


def quiz_03():
    """확인 문제 3: 출력 맞히기"""
    a = [1, 2]
    b = a
    b.append(3)
    print(a, a is b)


def quiz_04():
    """확인 문제 4: 오류 고치기(고친 코드)"""
    wafers = {"W_00", "W_01"}
    wafers.add("W_02")
    print(sorted(wafers))


def quiz_05():
    """확인 문제 5: 오류 고치기(고친 코드)"""
    record = {"lot_id": "LOT_00"}
    print(record.get("slack"))


def quiz_06():
    """확인 문제 6: 빈칸 채우기 정답"""
    records = [
        {"wafer_id": "W_00", "slack": 0.03},
        {"wafer_id": "W_01", "slack": 0.12},
        {"wafer_id": "W_02", "slack": 0.01},
    ]
    risky = [r["wafer_id"] for r in records if r["slack"] < 0.05]
    print(risky)


def quiz_07():
    """확인 문제 7: 교재 한 줄 읽어 보기"""
    result = (4998, 2)
    body, head = result
    print(body, head)


def quiz_08():
    """확인 문제 8: 교재 한 줄 읽어 보기"""
    records = [("LOT_00", "W_00"), ("LOT_00", "W_00"), ("LOT_00", "W_01")]
    full_key = {k for k in records}
    print(len(full_key))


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

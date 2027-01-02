"""
ch08_02_query_index.py  (8.2절)
8.1절의 분석 데이터베이스에 SQL로 질문하고, 인덱스를 만들기 전후의
실행 계획을 비교한다.
실행 위치: 저장소 루트 (먼저 ch08_01_build_db.py를 실행한다).
"""

import sqlite3

import pandas as pd

from ax_db import ANALYSIS_DB, connect
from ax_frame import load_dataset
from ax_stats import fail_rate

# 질문 1. 로트별 불량률. 6.1절의 groupby()와 같은 질문이다.
LOT_SQL = """
SELECT Lot_ID,
       COUNT(*)                 AS dies,
       SUM(Pass_Fail = 0)       AS fails,
       100.0 * AVG(Pass_Fail = 0) AS fail_pct
FROM process_die
GROUP BY Lot_ID
ORDER BY Lot_ID
"""
# 질문 2. 두 테이블을 4개 열 키로 병합하고 장비별로 묶는다.
JOIN_SQL = """
SELECT p.Equipment_ID,
       COUNT(*)                 AS dies,
       SUM(d.Worst_Slack < 0)   AS neg_slack,
       AVG(d.Worst_Slack)       AS mean_slack
FROM design_die AS d
JOIN process_die AS p USING (Lot_ID, Wafer_ID, Die_X, Die_Y)
GROUP BY p.Equipment_ID
"""
# 질문 3. 한 로트에서 슬랙이 음수인 다이의 챔버 온도.
SLACK_SQL = """
SELECT COUNT(*), AVG(p.Chamber_Temp)
FROM design_die AS d
JOIN process_die AS p USING (Lot_ID, Wafer_ID, Die_X, Die_Y)
WHERE p.Lot_ID = ? AND d.Worst_Slack < 0
"""
# 질문 4. 장비와 기간 조건. 값은 ?로 전달하고, 끝 날짜는 뺀다.
RANGE_SQL = """
SELECT COUNT(*), AVG(Chamber_Temp), SUM(Pass_Fail = 0)
FROM process_die
WHERE Equipment_ID = ?
  AND Timestamp >= ? AND Timestamp < ?
"""
RANGE_PARAMS = ("ETCHER_B", "2026-01-10", "2026-01-12")
EQUIPMENTS = ["ETCHER_A", "ETCHER_B"]
# 조건 열을 1개만 지정해 인덱스 사용 여부를 비교한다.
CONDITIONS = [
    ("Equipment_ID", "=", "ETCHER_B"),
    ("Timestamp", ">=", "2026-01-10"),
]
INDEX_SQL = (
    "CREATE INDEX idx_process_equipment_ts "
    "ON process_die (Equipment_ID, Timestamp)"
)


def plan(con: sqlite3.Connection, sql: str, params=()) -> str:
    """EXPLAIN QUERY PLAN의 설명 열만 이어 붙여 돌려준다."""
    rows = con.execute("EXPLAIN QUERY PLAN " + sql, params).fetchall()
    return " / ".join(row[-1] for row in rows)


def show_queries(con: sqlite3.Connection) -> None:
    """4개 질문의 결과를 출력하고 질문 1을 pandas 계산과 대조한다."""
    lots = pd.read_sql_query(LOT_SQL, con)
    pdf = load_dataset().groupby("Lot_ID", observed=True)["Pass_Fail"]
    diff = (lots["fail_pct"] - pdf.agg(fail_rate).to_numpy()).abs()
    print("[질문 1] 로트별 불량 다이 수와 불량률")
    print("  로트    불량 다이 수  다이 수  불량률(%)")
    for row in lots.itertuples(index=False):
        print(
            f"  {row.Lot_ID}  {row.fails:>12}  {row.dies:>7}"
            f"  {row.fail_pct:>9.1f}"
        )
    same = int((diff < 1e-9).sum())  # 소수 계산의 오차는 무시한다.
    print(
        f"  pandas 계산과 불량률이 같은 로트 : {same} / {len(diff)}개"
    )
    print("[질문 2] 장비별 설계 분석 결과 (두 테이블 병합)")
    print("  장비      다이 수  슬랙 음수 다이 수  평균 슬랙(ns)")
    for eq, dies, neg, mean in con.execute(JOIN_SQL):
        print(f"  {eq}  {dies:>7}  {neg:>17}  {mean:>13.3f}")
    n, temp = con.execute(SLACK_SQL, ("LOT_08",)).fetchone()
    print("[질문 3] LOT_08에서 슬랙이 음수인 다이")
    print(f"  다이 수 {n}개, 평균 챔버 온도 {temp:.2f}")
    _, start, end = RANGE_PARAMS
    print(f"[질문 4] 장비별 기간 조회 ({start} 이상 {end} 미만)")
    print("  장비      다이 수  평균 챔버 온도  불량 다이 수")
    for eq in EQUIPMENTS:  # SQL은 그대로 두고 값만 바꾼다.
        params = (eq, start, end)
        n, temp, fails = con.execute(RANGE_SQL, params).fetchone()
        print(f"  {eq}  {n:>7}  {temp:>14.2f}  {fails:>12}")


def show_index(con: sqlite3.Connection) -> None:
    """인덱스를 만들기 전후와 조건 열에 따른 실행 계획을 비교한다."""
    with con:  # 다시 실행해도 같은 비교가 되도록 먼저 지운다.
        con.execute("DROP INDEX IF EXISTS idx_process_equipment_ts")
    before = plan(con, RANGE_SQL, RANGE_PARAMS)
    with con:
        con.execute(INDEX_SQL)
    after = plan(con, RANGE_SQL, RANGE_PARAMS)
    print("[실행 계획 1] 질문 4의 조회")
    for label, text in [("만들기 전", before), ("만든 뒤", after)]:
        head, _, cond = text.partition(" (")
        print(f"  인덱스 {label}")
        print(f"    {head}")
        if cond:  # 인덱스로 좁힌 조건은 다음 줄에 적는다.
            print(f"    ({cond}")
    print("[실행 계획 2] 인덱스를 만든 뒤, 조건 열이 1개일 때")
    for column, operator, value in CONDITIONS:
        sql = f"SELECT * FROM process_die WHERE {column} {operator} ?"
        head = plan(con, sql, (value,)).partition(" (")[0]
        print(f"  {column} 조건만 지정")
        print(f"    {head}")


def report() -> None:
    """질문 4개의 결과와 실행 계획을 출력한다."""
    if not ANALYSIS_DB.exists():
        raise FileNotFoundError(
            "분석 데이터베이스가 없다. "
            "ch08_01_build_db.py를 먼저 실행한다."
        )
    con = connect(ANALYSIS_DB)
    try:
        print("=" * 64)
        print(" SQL 질문 4개와 인덱스 실행 계획")
        print("=" * 64)
        show_queries(con)
        print("-" * 64)
        show_index(con)
    finally:
        con.close()
    print("-" * 64)
    print(
        "  [확인 범위] 결과와 실행 계획만 확인했고,"
        " 조회 시간은 측정하지 않았다."
    )
    print("=" * 64)


if __name__ == "__main__":
    report()

"""
ch03_01_module_pipeline.py
공통 모듈을 조립해 로트별 요약을 만들고 이전 JSON 자산과 대조한다.
대조할 폴더를 인자로 주지 않으면 2.4절 결과(data/parsed)를 쓴다.
"""

import json
import sys
from pathlib import Path

from ax_settings import LOG_DIR, PARSED_DIR, REPO_ROOT, THRESHOLD
from ax_sta import load_records
from ax_summary import group_by_lot, summarize
from ax_text import pad


def load_previous(folder: Path, lot_id: str) -> dict | None:
    """폴더의 로트 JSON(요약·관찰 기준)을 읽는다. 없으면 None."""
    path = folder / f"{lot_id.lower()}.json"
    if not path.exists():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    return payload


def report(compare_dir: Path) -> None:
    """로트별 요약을 출력하고 이전 결과와 비교한다."""
    print("=" * 62)
    print(" 모듈 조립 파이프라인: 로트별 요약과 이전 자산 대조")
    print("=" * 62)

    records = load_records()
    if not records:
        print(f"  [FAIL] 리포트 파일이 없다 : {LOG_DIR}")
        print("         data/log_generator.py 를 먼저 실행한다.")
        print("=" * 62)
        return

    print(f"  관찰 기준 : 슬랙 {THRESHOLD} ns 미만")
    shown = compare_dir.resolve().relative_to(REPO_ROOT, walk_up=True)
    print(f"  대조 대상 : {shown}")
    print("-" * 62)
    print(f"  {pad('로트', 10)}{pad('건수', 8)}{pad('위험', 8)}대조")
    print("-" * 62)
    compared = matched = 0
    for lot_id, group in sorted(group_by_lot(records).items()):
        summary = summarize(group, THRESHOLD)
        before = load_previous(compare_dir, lot_id)
        if before is None:
            verdict = "비교 대상 없음"
        else:
            compared += 1
            if summary == before["summary"]:
                matched += 1
                verdict = "일치"
            else:
                old = before["summary"]["risky_count"]
                base = before["threshold"]
                verdict = f"불일치 (이전 위험 {old}, 이전 기준 {base})"
        count = pad(str(summary["record_count"]), 8)
        risky = pad(str(summary["risky_count"]), 8)
        print(f"  {pad(lot_id, 10)}{count}{risky}{verdict}")

    print("-" * 62)
    total = summarize(records, THRESHOLD)
    count = pad(str(total["record_count"]), 8)
    risky = str(total["risky_count"])
    print(f"  {pad('합계', 10)}{count}{risky}")
    print(f"  대조한 로트 {compared}개 중 일치 {matched}개")
    print("  [확인 범위] 요약 항목만 대조했다. 레코드 본문은 미대조")
    print("=" * 62)


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else PARSED_DIR
    report(target)

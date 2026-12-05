#!/usr/bin/env python3
"""unixtime_converter.py — Unix 时间戳 ↔ 可读时间 双向转换（离线、无依赖）。

用法:
  python3 unixtime_converter.py 1764924600        # 时间戳 -> 本地/UTC 时间
  python3 unixtime_converter.py "2026-12-05 18:30" # 时间 -> 时间戳（按本地时区）
  python3 unixtime_converter.py --utc "2026-12-05 10:30" # 按 UTC 解析
"""
import argparse
import sys
from datetime import datetime, timezone

def ts_to_human(ts: float, show_ms_hint: bool = False) -> str:
    dt_local = datetime.fromtimestamp(ts).astimezone()
    dt_utc = datetime.fromtimestamp(ts, tz=timezone.utc)
    lines = [
        f"时间戳   : {int(ts) if ts == int(ts) else ts}",
        f"本地时间 : {dt_local:%Y-%m-%d %H:%M:%S %Z%z}",
        f"UTC      : {dt_utc:%Y-%m-%d %H:%M:%S %Z}",
        f"ISO 8601 : {dt_local.isoformat(timespec='seconds')}",
    ]
    if ts > 1e11:
        lines.append("提示     : 数值偏大，像是毫秒级时间戳，已按毫秒再算一次：")
        lines.append("  " + ts_to_human(ts / 1000).replace("\n", " / "))
    return "\n".join(lines)

def human_to_ts(text: str, use_utc: bool = False) -> str:
    text = text.strip().strip('"').strip("'")
    if text.endswith(("Z", "z")):
        text = text[:-1]
        use_utc = True
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d",
                "%Y/%m/%d %H:%M:%S", "%Y/%m/%d %H:%M", "%Y/%m/%d",
                "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M"):
        try:
            dt = datetime.strptime(text, fmt)
            break
        except ValueError:
            dt = None
    if dt is None:
        return f"无法解析时间: {text!r}（支持 YYYY-MM-DD [HH:MM[:SS]] 格式）"
    tz = timezone.utc if use_utc else None
    ts = dt.replace(tzinfo=tz or datetime.now().astimezone().tzinfo).timestamp()
    return f"{text} -> {int(ts)}" + ("（UTC）" if use_utc else "（本地时区）")

def main() -> int:
    p = argparse.ArgumentParser(description="Unix 时间戳与可读时间互转")
    p.add_argument("value", help="时间戳（支持秒/毫秒）或时间字符串")
    p.add_argument("--utc", action="store_true", help="按 UTC 解析时间字符串")
    args = p.parse_args()
    v = args.value.strip()
    if v.lstrip("-").isdigit():
        ts = int(v) / (1000 if int(v) > 1e11 else 1)
        print(ts_to_human(ts))
    else:
        try:
            ts = float(v)
            print(ts_to_human(ts))
        except ValueError:
            print(human_to_ts(v, use_utc=args.utc))
    return 0

if __name__ == "__main__":
    sys.exit(main())

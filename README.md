# unixtime-converter

一个离线可用的 Unix 时间戳 ↔ 可读时间双向转换小工具。单文件 Python，标准库实现，零第三方依赖，所有计算都在本机完成，不上传任何数据。

## 为什么要有它

排查日志、看 API 返回、写脚本时经常需要把时间戳换算成看得懂的时间，或者反过来。在线转换器要联网，还会带广告和追踪；这个脚本只要一个文件，断网也能用。

## 用法

```bash
# 时间戳 -> 本地时间 + UTC + ISO 8601
python3 unixtime_converter.py 1764924600

# 时间字符串 -> 时间戳（按本机时区）
python3 unixtime_converter.py "2026-12-05 18:30"

# 按 UTC 解析
python3 unixtime_converter.py --utc "2026-12-05 10:30"
```

## 说明

- 自动识别秒级和毫秒级时间戳（大于 1e11 按毫秒处理，并给出换算提示）。
- 支持的时间格式：`YYYY-MM-DD [HH:MM[:SS]]`、`YYYY/MM/DD [HH:MM[:SS]]`，以及 ISO 8601 的 `YYYY-MM-DDTHH:MM[:SS]`。结尾带 `Z` 时按 UTC 解析。
- 需要本机装有 Python 3.6+，无其他要求。

## 许可

MIT

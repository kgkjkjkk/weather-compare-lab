# Weather Compare · 双源降水概率对照

Offline Python example inspired by a personal Android weather app. All input data is synthetic.

```sh
python compare.py sample.json
python test.py
```

同一小时在两个接口里可能分别写作北京时间 08:00 和 UTC 00:00。程序先转换为 UTC，再对齐小时。示例首行的 0% 与 25% 相差 25 个百分点。单方缺报时保留 null，避免把缺报当作无雨。只有时间范围、地区和降水事件定义一致时，差值才适合比较。

这是 CleanWeather 的独立离线示例。没有发布 Android 私有工程、真实地点、密钥或联网请求。

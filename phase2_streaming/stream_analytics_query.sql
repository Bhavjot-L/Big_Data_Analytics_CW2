-- Aggregate shopping events by category in 10-second windows
SELECT
    category,
    System.Timestamp() AS WindowEnd,
    COUNT(*) AS EventVolume,
    AVG(metric_value) AS AvgMetricValue,
    MAX(latency_ms) AS MaxLatencyMs
INTO
    [shopping-output]
FROM
    [shopping-input] TIMESTAMP BY event_timestamp
GROUP BY
    category,
    TumblingWindow(second, 10)


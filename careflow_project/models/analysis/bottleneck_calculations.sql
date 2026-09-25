WITH transitions AS (
    SELECT
        e1.case_id,
        e1.activity AS from_activity,
        e2.activity AS to_activity,
        TIMESTAMP_DIFF(e2.event_time, e1.event_time, MINUTE) AS transition_minutes
    FROM {{ ref('event_log') }} e1
    JOIN {{ ref('event_log') }} e2
      ON e1.case_id = e2.case_id
     AND e2.event_order = e1.event_order + 1
)

SELECT
    from_activity,
    to_activity,
    AVG(transition_minutes) AS avg_transition_time_minutes,
    COUNT(*) AS transition_count
FROM transitions
GROUP BY from_activity, to_activity
ORDER BY avg_transition_time_minutes DESC

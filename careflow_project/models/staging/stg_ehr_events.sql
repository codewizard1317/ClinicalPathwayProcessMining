WITH raw AS (
    SELECT
        PatientID,
        Activity,
        TIMESTAMP(Timestamp) AS event_time
    FROM `project-9ce5fea2-4bd8-42e8-810.ehr_raw.ehr_event_logs`
)

SELECT
    PatientID,
    Activity,
    event_time,
    DATE(event_time) AS event_date,
    FORMAT_TIMESTAMP('%H:%M', event_time) AS event_hour,
    ROW_NUMBER() OVER (PARTITION BY PatientID ORDER BY event_time) AS event_order
FROM raw

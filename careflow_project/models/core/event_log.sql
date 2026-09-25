

WITH staged AS (
    SELECT
        PatientID AS case_id,              -- unique process instance
        Activity AS activity,              -- hospital step performed
        event_time                         -- cleaned timestamp
    FROM {{ ref('stg_ehr_events') }}
),

normalized AS (
    SELECT
        case_id,
        activity,
        event_time,
        DATE(event_time) AS event_date,
        FORMAT_TIMESTAMP('%H:%M', event_time) AS event_hour,
        ROW_NUMBER() OVER (
            PARTITION BY case_id ORDER BY event_time
        ) AS event_order
    FROM staged
)

SELECT * FROM normalized

{{ config(materialized='table') }}

WITH source AS (
    SELECT * FROM {{ source('bronze', 'weather_raw') }}
),

cleaned AS (
    SELECT
        
        TRY_CAST(REPLACE(CAST([time] AS VARCHAR(50)), 'T', ' ') AS DATETIME2) AS observation_time,
        CAST(temperature_c AS DECIMAL(5,2)) AS temperature_c,
        CAST(humidity_pct AS DECIMAL(5,2)) AS humidity_pct,
        CAST(wind_speed_kmh AS DECIMAL(5,2)) AS wind_speed_kmh,
        UPPER(TRIM(city)) AS city,
        _loaded_at
    FROM source
    WHERE temperature_c IS NOT NULL
      AND humidity_pct BETWEEN 0 AND 100
)

SELECT * FROM cleaned
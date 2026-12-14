{{ config(materialized='table') }}

WITH site_data AS (
    SELECT DISTINCT
        site_name
    FROM {{ ref('stg_fuel') }}
)

SELECT
    ROW_NUMBER() OVER (ORDER BY site_name) AS site_key,
    site_name
FROM site_data
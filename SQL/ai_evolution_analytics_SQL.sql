SELECT 'AI Evolution Analytics Project' AS message;

CREATE database ai_evolution_analytics;
use ai_evolution_analytics;

create table ai_publications(
	Entity varchar(100),
	Code varchar(100),
 	Year INT,
    Publication INT
    );

SELECT COUNT(*) AS total_records
FROM ai_publications;

select * from ai_publications limit 10;

select
MIN(YEAR) AS first_year,
max(YEAR) AS last_year,
count(distinct YEAR) AS total_years
from ai_publications;

SELECT
    SUM(Entity IS NULL) AS missing_entity,
    SUM(Code IS NULL) AS missing_code,
    SUM(Year IS NULL) AS missing_year,
    SUM(Publication IS NULL) AS missing_publications
FROM ai_publications;

SELECT COUNT(*) AS empty_codes
FROM ai_publications
WHERE Code = '';

SELECT
    SUM(Code IS NULL) AS null_codes,
    SUM(Code = '') AS empty_codes
FROM ai_publications;

SELECT
    SUM(Entity IS NULL) AS missing_entity,
    SUM(Code IS NULL OR Code = '') AS missing_code,
    SUM(Year IS NULL) AS missing_year,
    SUM(Publications IS NULL) AS missing_publications
FROM ai_publications;

DESCRIBE ai_publications;

SELECT
    SUM(Entity IS NULL) AS missing_entity,
    SUM(Code IS NULL OR Code = '') AS missing_code,
    SUM(Year IS NULL) AS missing_year,
    SUM(Publication IS NULL) AS missing_publications
FROM ai_publications;

SELECT Entity, Publication
FROM ai_publications
WHERE Year = 2024
ORDER BY Publication DESC
LIMIT 10;

SELECT Entity, Code, Publication
FROM ai_publications
WHERE Year = 2024
AND Code IS NOT NULL
AND Code != ''
AND (
    Code NOT LIKE 'OWID_%'
    OR Entity = 'Kosovo'
)
ORDER BY Publication DESC
LIMIT 10;

SELECT
    Year,
    SUM(Publication) AS Total_Publications
FROM ai_publications
WHERE Entity = 'World'
GROUP BY Year
ORDER BY Year ASC;

SELECT SUM(Publication)
FROM ai_publications
WHERE Entity = 'India';

SELECT
    Year,
    SUM(Publication) AS Total_Publications
FROM ai_publications
WHERE Entity = 'World'
GROUP BY Year
ORDER BY Year ASC;

SELECT
    Entity,
    SUM(Publication) AS Total_Publications
FROM ai_publications
WHERE Year = 2024
GROUP BY Entity
HAVING SUM(Publication) > 50000
ORDER BY Total_Publications DESC;

select count(distinct(Entity))
FROM ai_publications;

SELECT COUNT(DISTINCT(Year))
FROM ai_publications;

select count(*) publications from ai_publications;

SELECT
    Entity,
    Publication,
    CASE
        WHEN Publication > 50000 THEN 'High'
        WHEN Publication >= 10000 THEN 'Medium'
        ELSE 'Low'
    END AS Publication_Category
FROM ai_publications
WHERE Year = 2024;

SELECT
    CASE
        WHEN Publication > 50000 THEN 'High'
        WHEN Publication >= 10000 THEN 'Medium'
        ELSE 'Low'
    END AS Publication_Category,
COUNT(*) AS Entity_Count
FROM ai_publications
WHERE Year = 2024
GROUP BY Publication_Category;

SELECT COUNT(DISTINCT Year)
FROM ai_publications;

select Entity, Publication
from ai_publications
where Year = 2024;

SELECT
    Entity,
    Publication,
    CASE
        WHEN Publication > 50000 THEN 'High'
        WHEN Publication >= 10000 THEN 'Medium'
        ELSE 'Low'
    END AS Publication_Category
FROM ai_publications
WHERE Year = 2024;

SELECT
    CASE
        WHEN Publication > 50000 THEN 'High'
        WHEN Publication >= 10000 THEN 'Medium'
        ELSE 'Low'
    END AS Publication_Category,
COUNT(*) AS Entity_Count
FROM ai_publications
WHERE Year = 2024
GROUP BY Publication_Category;

select sum(Publication)
from ai_publications
where Entity = 'World'
and Year = 2024;

SELECT
    Entity,
    Publication,
    ROUND(
        (Publication / (
            SELECT SUM(Publication)
            FROM ai_publications
            WHERE Entity = 'World'
            AND Year = 2024
        )) * 100,
        2
    ) AS Contribution_Percentage
FROM ai_publications
WHERE Year = 2024
AND Code IS NOT NULL
AND Code != ''
AND (
    Code NOT LIKE 'OWID_%'
    OR Entity = 'Kosovo'
)
ORDER BY Contribution_Percentage DESC;

SELECT
    Entity,
    Publication,
    Publication / (
        SELECT SUM(Publication)
        FROM ai_publications
        WHERE Year = 2024
        AND Entity = 'World'
    ) * 100 AS Contribution_Percentage
FROM ai_publications
WHERE Year = 2024;

SELECT
    Entity,
    Publication,
    ROUND(
        (Publication / (
            SELECT SUM(Publication)
            FROM ai_publications
            WHERE Year = 2024
            AND Entity = 'World'
        )) * 100,
        2
    ) AS Contribution_Percentage
FROM ai_publications
WHERE Year = 2024
AND Code IS NOT NULL
AND Code != ''
AND (
    Code NOT LIKE 'OWID_%'
    OR Entity = 'Kosovo'
)
ORDER BY Contribution_Percentage DESC;

WITH Country_Data AS
(
    SELECT
        Entity,
        Code,
        Publication,
        ROUND(
            (Publication / (
                SELECT SUM(Publication)
                FROM ai_publications
                WHERE Year = 2024
                AND Entity = 'World'
            )) * 100,
            2
        ) AS Contribution_Percentage

    FROM ai_publications

    WHERE Year = 2024
    AND Code IS NOT NULL
    AND Code != ''
    AND (
        Code NOT LIKE 'OWID_%'
        OR Entity = 'Kosovo'
    )
)
SELECT *
FROM Country_Data
ORDER BY Contribution_Percentage DESC;

WITH Country_Data AS
(
    SELECT
        Entity,
        Code,
        Publication,
        ROUND(
            (Publication / (
                SELECT SUM(Publication)
                FROM ai_publications
                WHERE Year = 2024
                AND Entity = 'World'
            )) * 100,
            2
        ) AS Contribution_Percentage

    FROM ai_publications

    WHERE Year = 2024
    AND Code IS NOT NULL
    AND Code != ''
    AND (
        Code NOT LIKE 'OWID_%'
        OR Entity = 'Kosovo'
    )
)
SELECT *
FROM Country_Data
ORDER BY Contribution_Percentage DESC
LIMIT 10;

WITH Country_Data AS (
    SELECT
        Entity,
        Code,
        Publication
    FROM ai_publications
    WHERE Year = 2024
    AND Code IS NOT NULL
    AND Code != ''
    AND (
        Code NOT LIKE 'OWID_%'
        OR Entity = 'Kosovo'
    )
)
SELECT *
FROM Country_Data;

WITH Country_Data AS (
    SELECT
        Entity,
        Code,
        Publication,
        ROUND(
            (Publication / (
                SELECT SUM(Publication)
                FROM ai_publications
                WHERE Year = 2024
                AND Entity = 'World'
            )) * 100,
            2
        ) AS Contribution_Percentage
    FROM ai_publications
    WHERE Year = 2024
    AND Code IS NOT NULL
    AND Code != ''
    AND (
        Code NOT LIKE 'OWID_%'
        OR Entity = 'Kosovo'
    )
)
SELECT *
FROM Country_Data ORDER BY Contribution_Percentage DESC limit 10;

SELECT
    Entity,
    Publication,
    RANK() OVER (
        ORDER BY Publication DESC
    ) AS Publication_Rank
FROM ai_publications
WHERE Year = 2024;

select Year, Publication,
LAG(Publication) OVER(
order by Year)
as Prev_Year_Pubs
from ai_publications 
where Entity = 'World';

WITH Yearly_Data AS (
    SELECT
        Year,
        Publication,
        LAG(Publication) OVER (
            ORDER BY Year
        ) AS Prev_Year_Pubs
    FROM ai_publications
    WHERE Entity = 'World'
)
SELECT
    Year,
    Publication,
    Prev_Year_Pubs,
    ROUND(
        ((Publication - Prev_Year_Pubs) / Prev_Year_Pubs) * 100,
        2
    ) AS YoY_Growth_Percentage
FROM Yearly_Data;

select Year, Publication,
LAG(Publication) OVER(
order by Year)
as Prev_Year_Pubs
from ai_publications 
where Entity = 'World';

WITH Yearly_Data AS (
    SELECT
        Year,
        Publication,
        LAG(Publication) OVER (
            ORDER BY Year
        ) AS Prev_Year_Pubs
    FROM ai_publications
    WHERE Entity = 'World'
)
SELECT
    Year,
    Publication,
    Prev_Year_Pubs,
    ROUND(
        ((Publication - Prev_Year_Pubs) / Prev_Year_Pubs) * 100,
        2
    ) AS YoY_Growth_Percentage
FROM Yearly_Data
ORDER BY YoY_Growth_Percentage DESC
LIMIT 1;
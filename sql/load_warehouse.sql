INSERT INTO dim_location (latitude, longitude)
SELECT DISTINCT latitude, longitude
FROM housing_staging
ON CONFLICT (latitude, longitude) DO NOTHING;

INSERT INTO dim_income (income_category)
SELECT DISTINCT
    CASE
        WHEN median_income < 25000 THEN 'Faible'
        WHEN median_income < 50000 THEN 'Moyen'
        WHEN median_income < 75000 THEN 'ElevE'
        ELSE 'Tres eleve'
    END
FROM housing_staging
ON CONFLICT (income_category) DO NOTHING;

INSERT INTO dim_house_age (age_category)
SELECT DISTINCT
    CASE
        WHEN house_age < 10 THEN 'Récent'
        WHEN house_age < 25 THEN 'Intermédiaire'
        WHEN house_age < 40 THEN 'Ancien'
        ELSE 'Très ancien'
    END
FROM housing_staging
ON CONFLICT (age_category) DO NOTHING;
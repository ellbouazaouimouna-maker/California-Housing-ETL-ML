CREATE TABLE IF NOT EXISTS dim_location (
    location_id SERIAL PRIMARY KEY,
    latitude DOUBLE PRECISION NOT NULL,
    longitude DOUBLE PRECISION NOT NULL,
    UNIQUE (latitude, longitude)
);
CREATE TABLE IF NOT EXISTS dim_income (
    income_id SERIAL PRIMARY KEY,
    income_category VARCHAR(30) NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS dim_house_age (
    age_id SERIAL PRIMARY KEY,
    age_category VARCHAR(30) NOT NULL UNIQUE
);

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
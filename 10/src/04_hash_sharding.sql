-- Modul 10 - Data Terdistribusi
-- Hash sharding: primary key di-hash sehingga baris tersebar, tetapi
-- query rentang tidak bisa ditekan ke tablet tertentu.

CREATE TABLE user_hash (
    id INT,
    name VARCHAR,
    PRIMARY KEY(id HASH)
);

INSERT INTO user_hash VALUES
    (1, 'user hash 1'), (2, 'user hash 2'), (3, 'user hash 3'),
    (4, 'user hash 4'), (5, 'user hash 5'), (6, 'user hash 6');

SELECT * FROM user_hash;

-- Tiga skenario pengujian seperti pada modul
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_hash;
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_hash WHERE id=1;
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_hash WHERE id>2 AND id<6;

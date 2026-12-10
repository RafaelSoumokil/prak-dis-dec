-- Modul 10 - Data Terdistribusi
-- Range sharding: pemetaan baris ke tablet berdasarkan rentang primary key.

-- Tabel dengan 1 tablet (default)
CREATE TABLE user_range (
    id INT,
    name VARCHAR(50),
    PRIMARY KEY(id ASC)
);

INSERT INTO user_range VALUES
    (1, 'user range 1'), (2, 'user range 2'), (3, 'user range 3'),
    (4, 'user range 4'), (5, 'user range 5'), (6, 'user range 6');

SELECT * FROM user_range;

-- Tabel yang dibagi menjadi 4 tablet: 1-3, 4-6, 7-9, dan >= 10
CREATE TABLE users (
    user_id INT,
    username VARCHAR,
    PRIMARY KEY (user_id ASC)
) SPLIT AT VALUES ((3), (6), (9));

INSERT INTO users VALUES
    (1, 'user 1'), (2, 'user 2'), (3, 'user 3'),
    (4, 'user 4'), (5, 'user 5'), (6, 'user 6');

-- Jumlah tablet: user_range = 1, users = 4
SELECT num_tablets FROM yb_table_properties('user_range'::regclass);
SELECT num_tablets FROM yb_table_properties('users'::regclass);

-- Pengujian pembacaan data
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_range;
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_range WHERE id=1;
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_range WHERE id > 2 and id < 6;
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM users;
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM users WHERE user_id=1;

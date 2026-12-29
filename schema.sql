-- Sample schema mirroring the Kaggle Intro to SQL exercises (Hacker News style).
CREATE TABLE authors (
    author_id INTEGER PRIMARY KEY,
    name      TEXT NOT NULL
);

CREATE TABLE stories (
    story_id   INTEGER PRIMARY KEY,
    title      TEXT NOT NULL,
    author_id  INTEGER NOT NULL REFERENCES authors(author_id),
    score      INTEGER NOT NULL,
    comments   INTEGER NOT NULL,
    posted_on  TEXT NOT NULL
);

INSERT INTO authors (author_id, name) VALUES
    (1, 'alexisbcook'), (2, 'dansbecker'), (3, 'ryanholbrook'), (4, 'quietauthor');

INSERT INTO stories (story_id, title, author_id, score, comments, posted_on) VALUES
    (1, 'Hello Kaggle',        1, 120,  4, '2026-01-02'),
    (2, 'Intro to SQL',        1, 340, 12, '2026-01-05'),
    (3, 'Pandas tricks',       2,  90,  7, '2026-01-05'),
    (4, 'Feature engineering', 2, 210,  0, '2026-02-11'),
    (5, 'Deep learning notes', 3,  15,  1, '2026-02-14'),
    (6, 'SQL joins explained', 1, 400, 25, '2026-03-01');

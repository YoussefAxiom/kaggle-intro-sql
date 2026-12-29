-- 1. Select, From & Where
SELECT title, score FROM stories WHERE score > 100 ORDER BY score DESC;

-- 2. Group By, Having & Count: stories and total comments per author
SELECT a.name, COUNT(*) AS story_count, SUM(s.comments) AS total_comments
FROM stories s
JOIN authors a ON a.author_id = s.author_id
GROUP BY a.name
HAVING SUM(s.comments) > 0
ORDER BY total_comments DESC;

-- 3. Order By + LIMIT: the five busiest stories
SELECT title, comments FROM stories ORDER BY comments DESC LIMIT 5;

-- 4. As & With: a CTE that ranks authors by total score
WITH totals AS (
    SELECT a.name, SUM(s.score) AS total_score
    FROM stories s
    JOIN authors a ON a.author_id = s.author_id
    GROUP BY a.name
)
SELECT name, total_score FROM totals ORDER BY total_score DESC;

-- 5. Joining Data: stories with their author, including authors with no stories
SELECT a.name, COALESCE(s.title, '(no stories)') AS title
FROM authors a
LEFT JOIN stories s ON s.author_id = a.author_id
ORDER BY a.name, title;

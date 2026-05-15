SELECT t.fullname, ROUND(AVG(g.grade), 2) as avg_grade
FROM teachers t
JOIN subjects s ON t.id = s.teacher_id
JOIN grades g ON s.id = g.subject_id
WHERE t.id = 3  -- 3 це ID викладача
GROUP BY t.id;
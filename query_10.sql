SELECT DISTINCT sub.name
FROM subjects sub
JOIN grades g ON sub.id = g.subject_id
JOIN teachers t ON t.id = sub.teacher_id
WHERE g.student_id = 1 AND t.id = 2; -- ID студента 1, викладача 2
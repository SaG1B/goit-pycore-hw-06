SELECT g.name, ROUND(AVG(gr.grade), 2) as avg_grade
FROM groups g
JOIN students s ON g.id = s.group_id
JOIN grades gr ON s.id = gr.student_id
WHERE gr.subject_id = 1  -- 1 це ID предмета
GROUP BY g.id;
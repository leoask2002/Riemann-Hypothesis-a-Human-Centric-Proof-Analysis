-- 1. Which theorem nodes reach the most distinct consumers in up to four links?
SELECT id, name, file, line, direct, shell2, shell3, shell4, reach4
FROM ranked
WHERE is_theorem = 1
ORDER BY reach4 DESC, id
LIMIT 20;

-- 2. Which internal declarations occur directly in the submitted RH declaration?
-- kind_mask 1 = type/signature, 2 = value/proof, 3 = both.
SELECT p.id, p.name, p.file, p.line, e.kind_mask
FROM nodes AS target
JOIN edges AS e ON e.consumer = target.id
JOIN nodes AS p ON p.id = e.prerequisite
WHERE target.name = 'riemannHypothesis' AND target.file = 'Main.lean'
ORDER BY e.kind_mask, p.id;

-- 3. How many nodes are prerequisites of every target, and of at least one?
-- target_key lists the five bits. Closures include each target itself.
SELECT sum(target_mask = 31) AS in_all_five,
       sum(target_mask <> 0) AS in_at_least_one,
       count(*) AS all_project_declarations
FROM ranked;

-- 4. For one theorem, how much do path counts differ from distinct as-yet-unseen users?
SELECT id, name, file, line, direct,
       w2, shell2, w3, shell3, w4, shell4, reach4
FROM ranked
WHERE name = 'ReciprocityTheory.Gal.apply_mem_iff_of_mem_Dec'
ORDER BY id;

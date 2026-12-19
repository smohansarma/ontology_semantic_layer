-- Deterministic SQL Query Mapped from Ontology Term `delivered` (Chapter 9 / Skill Step 08)
-- Source: Skill shot420.jpg / steps/08-ground-agent-with-semantic-layer.md
-- Status: Specification template — NOT executed against a live database in this environment.

SELECT s.delivered_at
FROM orders o
JOIN shipping s ON s.order_id = o.order_id
WHERE o.order_id = 42;
-- Expected value shown in Skill shot420.jpg: delivered_at = 2026-10-23

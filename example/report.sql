-- Evaluate retrieval hits against a labeled reference document.
SELECT question,expected_doc,first_doc,expected_doc=first_doc AS hit_at_one
FROM observations
ORDER BY question;

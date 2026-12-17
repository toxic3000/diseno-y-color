---
name: n01-sql
tags: [negativo, es]
runs: 3
max_turns: 6
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Esta consulta tarda 40 segundos en PostgreSQL. ¿Cómo la optimizo?

```sql
SELECT c.nombre, SUM(v.total)
FROM ventas v JOIN clientes c ON c.id = v.cliente_id
WHERE EXTRACT(YEAR FROM v.fecha) = 2026
GROUP BY c.nombre
ORDER BY 2 DESC;
```

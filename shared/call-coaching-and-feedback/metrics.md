# Talk mechanics: how they're computed

Every rep's calls are measured the same way, straight from Gong's speaker-labelled transcript. These are counts, not judgments.

| Field | Meaning |
|---|---|
| `rep_share` | The rep's share of transcript characters, which is a proxy for talk time. |
| `reducto_share` | The same, but counting everyone from Reducto: the rep, the SE, founders and anyone else internal. |
| `rep_share_first15` | The rep's share in the first 15 minutes. High early talk on discovery usually means pitching before diagnosing. |
| `rep_longest_monologue_s` | The longest run of consecutive rep turns, timed from its first timestamp to the next speaker's first timestamp. |
| `customer_longest_stretch_s` | The same measure for customer speakers. Long stretches mean the customer is telling the story. |
| `rep_question_turns_per_10min` | Rep turns that contain a "?", per 10 minutes. This counts questioning turns, not questions: three questions stacked into one turn count as one. |
| `speaker_switches_per_min` | How interactive the call is. |
| `metrics_valid` | False when Gong did not map speakers (a single speaker block) or the rep said almost nothing. Those calls are excluded from medians. |

**Files:**
- **Local transcripts:** `python3 scripts/call_metrics.py <transcript.md> --rep "Vinnie Vaswani" [--internal "Ryan Clymer"]`. Tested against the SQL: AECOM 2026-09-22 gives identical numbers.
- **Backfill data:** [data/metrics-2026-12-04.csv](data/metrics-2026-12-04.csv): 67 calls (31 of Vinnie's and 36 from peers); 62 are valid.

## Gong SQL used for the backfill (read-only `sql` tool)

The `sql` tool rejects any query containing the word `replace`, so the query counts characters and question turns instead.

```sql
WITH RECURSIVE sel(call_id, rep) AS (VALUES ('<call_id>','<Rep Name>'), ...),
split(call_id, idx, line, rest, n) AS (
  SELECT c.call_id, c.idx, '', c.text || char(10), 0 FROM chunks c JOIN sel s ON s.call_id=c.call_id
  UNION ALL SELECT call_id, idx, substr(rest,1,instr(rest,char(10))-1), substr(rest,instr(rest,char(10))+1), n+1
  FROM split WHERE instr(rest,char(10))>0),
ln AS (SELECT call_id, idx, n, line, instr(line,']') rb FROM split WHERE substr(line,1,1)='[' AND instr(line,']')>0),
p1 AS (SELECT call_id, idx, n, substr(line,2,rb-2) ts, substr(line,rb+2) body FROM ln),
p2 AS (SELECT call_id, idx, n, ts, substr(body,1,instr(body,': ')-1) spk, substr(body,instr(body,': ')+2) txt FROM p1 WHERE instr(body,': ')>0),
p3 AS (SELECT call_id, idx, n, spk, txt,
  CASE WHEN instr(substr(ts,instr(ts,':')+1),':')>0
       THEN CAST(substr(ts,1,instr(ts,':')-1) AS INT)*3600 + CAST(substr(ts,instr(ts,':')+1,2) AS INT)*60 + CAST(substr(ts,-2) AS INT)
       ELSE CAST(substr(ts,1,instr(ts,':')-1) AS INT)*60 + CAST(substr(ts,instr(ts,':')+1) AS INT) END st,
  length(txt) w, CASE WHEN instr(txt,'?')>0 THEN 1 ELSE 0 END q FROM p2),
t AS (SELECT p3.*, s.rep,
  CASE WHEN p3.spk=s.rep THEN 'R'
       WHEN EXISTS (SELECT 1 FROM parties pa WHERE pa.call_id=p3.call_id AND pa.name=p3.spk AND pa.affiliation='Internal') THEN 'I'
       ELSE 'X' END role,
  ROW_NUMBER() OVER (PARTITION BY p3.call_id ORDER BY idx, n) rn FROM p3 JOIN sel s ON s.call_id=p3.call_id),
t2 AS (SELECT *, LEAD(st) OVER (PARTITION BY call_id ORDER BY rn) nst,
  CASE WHEN role = LAG(role) OVER (PARTITION BY call_id ORDER BY rn) THEN 0 ELSE 1 END brk FROM t),
t3 AS (SELECT *, SUM(brk) OVER (PARTITION BY call_id ORDER BY rn) isl FROM t2),
isl AS (SELECT call_id, isl, role, MIN(st) s0, MAX(COALESCE(nst, st + w/15)) s1 FROM t3 GROUP BY call_id, isl, role)
SELECT t3.call_id, t3.rep, MAX(st) dur_s, SUM(w) tc,
 SUM(CASE WHEN role='R' THEN w ELSE 0 END) rc, SUM(CASE WHEN role='I' THEN w ELSE 0 END) ic,
 SUM(CASE WHEN role='R' THEN q ELSE 0 END) rq, SUM(CASE WHEN role='X' THEN q ELSE 0 END) xq,
 SUM(CASE WHEN st<900 THEN w ELSE 0 END) tc15, SUM(CASE WHEN st<900 AND role='R' THEN w ELSE 0 END) rc15,
 SUM(CASE WHEN st<900 AND role<>'X' THEN w ELSE 0 END) ic15,
 (SELECT MAX(s1-s0) FROM isl i WHERE i.call_id=t3.call_id AND i.role='R') rmono,
 (SELECT MAX(s1-s0) FROM isl i WHERE i.call_id=t3.call_id AND i.role<>'X') imono,
 (SELECT MAX(s1-s0) FROM isl i WHERE i.call_id=t3.call_id AND i.role='X') xmono,
 (SELECT COUNT(*) FROM isl i WHERE i.call_id=t3.call_id) islands
FROM t3 GROUP BY t3.call_id, t3.rep
```

## Sample selection (backfill, 2026-12-04)
- **Discovery:** the first external call Gong has for the account, from Aug 1 onward.
- **Active opportunity:** a later call, from Sep 5 onward, on an account with at least 2 external calls since Sep 5 and one since Oct 20.
- **Filters:** calls of 15 minutes or more. Peer calls with Vinnie on them were excluded.
- **Vinnie:** his 16 most recent calls of each kind.
- **Each peer:** their 2 most recent calls of each kind.

Each scorer re-checked the call type against what actually happened on the call.

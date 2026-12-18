# Architecture and novelty

## Research proposition

CiteKeep explores whether persistent, feedback-driven memory improves longitudinal business data consistency and local SEO recommendations compared with a memoryless baseline.

## Data flow

```text
Flyer / CSV / Manual input
          |
          v
   Extraction + validation
          |
          v
 PostgreSQL verified record <---- Owner approval
          |                            ^
          v                            |
 Historical comparison + Hindsight recall
          |
          v
 Explainable audit suggestions
          |
          v
       Human review
          |
          +---- approved ----> Update PostgreSQL + Hindsight retain
          |
          +---- rejected ----> Keep verified data unchanged
```

## Memory boundaries

- PostgreSQL stores current verified business fields, raw submissions, audit suggestions and event metadata.
- Hindsight stores contextual facts and approved correction history for retrieval and reasoning.
- A separate memory bank per business prevents cross-business context leakage.
- Shared directory rules must contain generic guidance only, not customer-specific facts.

## Evaluation

Compare a memoryless baseline with the memory-enabled agent on the same synthetic business histories.

Suggested metrics:
- Field extraction accuracy
- NAP mismatch detection precision, recall and F1
- Duplicate detection precision/recall (once implemented)
- Recall relevance: whether retrieved memories are relevant to the current business and field
- Repeated correction rate
- Human recommendation acceptance rate

Report dataset size, test cases, prompts, model version and whether results are synthetic. Do not claim improvement until measured.

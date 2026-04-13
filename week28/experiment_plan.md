## Hypothesis

I expect the agent to perform well on in-scope questions by retrieving relevant documents and providing citations. I expect it to struggle with out-of-scope questions, where fallback behavior may not always trigger correctly.

## Success Metric

Out-of-scope fallback rate >= 80%

## Stop Rule

If fallback rate < 80%, I will adjust the similarity threshold before making any other changes.

## What You Will Not Change

I will not modify the knowledge base for this experiment, since I want to evaluate the current retrieval system as-is.
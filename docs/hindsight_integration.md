# Hindsight integration checklist

1. Create a Hindsight Cloud project and API key.
2. Read the current official Cloud API documentation.
3. Implement the official retain operation in `app/memory/hindsight.py`.
4. Implement recall and parse returned memories into a normalized internal shape.
5. Add request timeouts, retries and safe error handling.
6. Add a test that retains a unique approved correction and recalls it in a later request.
7. Verify that memory banks are isolated by business ID.
8. Never retain rejected suggestions as verified facts.
9. Surface memory status honestly in the UI.

Official docs: https://docs.hindsight.ai/cloud/

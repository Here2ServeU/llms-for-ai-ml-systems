# Capstone: a small job for an LLM

Pick one small reading job, such as pulling the date and the price out of receipts you make up. Use made-up text, and nothing private.

- [ ] **The rules:** a system message with the job, the form and what to do when something is missing.
- [ ] **One good example** in the prompt.
- [ ] **The form check:** code that refuses any reply that doesn't fit.
- [ ] **The bill:** a monthly cost at three sizes, with today's prices and the date you looked.
- [ ] **A bad day plan:** a time limit, retries and a backup.
- [ ] **A golden set:** 10 cases with trusted answers. Two of them should be hard.
- [ ] **Two scores or more**, saved in a file, so you can compare after a change.
- [ ] **Teach it:** show someone your helper in 60 seconds.

You can do all of this with the pretend model. A real model is optional. If you use one, keep the key in `.env`.

# Course map

**Course 6 of 12** · 120 minutes · 3 stages, 4 lessons, in sections of 3 to 5 minutes, plus a lab

## The one picture

It is the word helper on your phone, with far more practice.

## Stage 1: How LLMs Actually Work (30 min)

**Goal:** See that an LLM predicts the next word, and learn what changes its answer.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[1.1 How LLMs Actually Work](stage-1/lesson-1-1/README.md)** | Next-Word Prediction | 4 min | Why a confident answer can still be wrong. |
|  | Tokens and Context | 5 min | Words, word pieces, and what happens when the window is full. |
|  | Temperature, top_p, and Seed | 4 min | Why the same prompt can give two answers. |
|  | Build Around It | 3 min | Plan for a part that does not always answer the same way. |
|  | Lab and checkpoint | 14 min | Count tokens offline, then compare saved answers at temperatures from 0.0 to 1.2. |

## Stage 2: Build With It (60 min)

**Goal:** Get answers your code can use, at a price and speed you planned for.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[2.1 Prompts a System Can Trust](stage-2/lesson-2-1/README.md)** | Who Says What | 4 min | System, user, and assistant messages. |
|  | Teach by Example | 4 min | One good, one bad. |
|  | Fill In the Form | 5 min | JSON schemas and provider settings. |
|  | When Users Give Orders | 3 min | Clean-up lowers the risk. It does not remove it. |
|  | Lab and checkpoint | 14 min | Build a prompt template that pulls names and dates into strict JSON. |
| **[2.2 Cost, Speed & Model Choice](stage-2/lesson-2-2/README.md)** | Two Prices | 4 min | Input and output cost different amounts. |
|  | Big or Small? | 4 min | Match the model to the job. |
|  | When It Fails | 4 min | HTTP 429, timeouts, retries, and a backup model. |
|  | Lab and checkpoint | 18 min | Work out the monthly cost at three sizes, then build a client with retries and a backup. |

## Stage 3: Test It & make ready (30 min)

**Goal:** Replace "looks good to me" with a score you can repeat.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[3.1 Testing & Judging LLM Answers](stage-3/lesson-3-1/README.md)** | Why Eyes Fail | 4 min | Broken formats, changed facts, and missing parts. |
|  | Checks That Never Change Their Mind | 4 min | Exact text, patterns, and schemas. |
|  | One Model Grades Another | 4 min | Use a small score range, and check a sample by hand. |
|  | Lab and checkpoint | 18 min | Run an offline test set on saved answers and log three scores. |

## The promise, and what proves it

> By the end, you explain how an LLM predicts tokens, write prompts that return reliable JSON, work out what a call costs, and test answers fairly.

`make ready` runs one check for each lesson.

| Lesson | You can | What proves it |
|:-:|---|---|
| 1.1 | Count tokens and find the steadiest setting | You can show which settings are steadier, and make check passes. |
| 2.1 | Get answers in a form my code can trust | Every reply matches the schema, and make check passes. |
| 2.2 | Price an AI service and keep it running | The client survives every fake failure, and make check passes. |
| 3.1 | Score answers and catch what broke | make check passes every test, and make ready is green. |

In this repo, `make my-check` scores your own work, and `make check` tests the course itself.

## Where it leads

Zero to AI Ch 16 · ARK Lesson 09

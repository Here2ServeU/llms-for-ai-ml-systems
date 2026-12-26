# Lesson 3: Cost, Speed & Model Choice

30 minutes · free and offline, on your own computer

> **Core idea:** Don't send a truck to deliver a letter.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** The JSON is valid. Is the answer right? *(Not always. The shape can be right and the facts wrong.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

A team uses the biggest model for every small question. It works well, until the bill arrives and the service
slows on its busiest day.

**Your station:** the third one. You **price the call, and protect it**.

```text
predict the next word -> ask with a form -> [PRICE AND PROTECT THE CALL] -> grade the answers
```

**Three steps today:**

1. **Price it:** input and output tokens
2. **Size it:** the smallest model that does the job
3. **Protect it:** limits, waits, and a backup

## Your 30 minutes

| Section | Time |
|---|:-:|
| 1. Two Prices | 4 min |
| 2. Big or Small? | 4 min |
| 3. When It Fails | 4 min |
| 4. Lab and checkpoint | 18 min |

---

## 1. Two Prices (4 min)

AI services charge for the tokens you send **and** the tokens you get back. The ones that come back usually cost more.

```text
cost = (tokens in x price in + tokens out x price out) / 1,000,000
```

**Guess first:** which costs more, a long question with a short answer, or the other way around?

<!-- run -->
```bash
python lesson-03-cost-speed-and-model-choice/demo/two_prices.py
```

**You should see:**

```text
long question, short answer (2000 in, 100 out): $0.0075
short question, long answer (100 in, 2000 out): $0.0303
```

These are **practice prices**: $3 in and $15 out, for one million tokens. Real prices change. Look on the provider's own price
page, on the day you plan.

**Prompt caching** can help. If you send the same long rules every time, many services charge less for the repeated part.

## New words

| Word | Plain words |
|---|---|
| **Latency** | How long you wait |
| **Rate limit** | How many calls you may make |
| **Backoff** | Waiting longer before each retry |

One more, for later in this lesson: **Prompt caching**: paying less for text you send again.

## 2. Big or Small? (4 min)

You don't send a truck to deliver a letter. A bigger model costs more and is often slower. So set a bar first, then pick the
**cheapest model that passes**.

**Guess first:** three models, and the bar is set. Which one wins?

<!-- run -->
```bash
python lesson-03-cost-speed-and-model-choice/demo/right_size.py
```

**You should see:**

```text
large   score 98%   one call $0.0105   passes
medium  score 96%   one call $0.0036   passes
small   score 81%   one call $0.0006   too weak
pick: medium
```

| Job | A good first try |
|---|---|
| Sort messages, pull out a date | A small model |
| Write a clear summary | A medium model |
| Hard steps, long documents | A large model |

The large model scored highest. The medium one is good enough, and costs about a third. "Good enough" only means something if
you have a test. You'll build one in the next lesson.

## 3. When It Fails (4 min)

Every service has a bad day. Know the three common ones:

| What happens | What it means | What to do |
|---|---|---|
| **HTTP 429** | You hit the **rate limit** | Wait, then try again |
| **Timeout** | No answer in time | Stop waiting, then try again |
| **HTTP 400** | Your request is wrong | Fix it. Trying again won't help |

**Backoff** means you wait longer each time: about 1 second, then 2, then 4. Add a small random part, called **jitter**:

**Guess first:** two clients retry. Will they knock at the same moment?

<!-- run -->
```bash
python lesson-03-cost-speed-and-model-choice/demo/waits.py
```

**You should see:**

```text
client A 1.0s 3.0s 4.5s
client B 1.2s 2.1s 4.1s
```

Without the random part, a thousand clients would all come back at the same moment, and knock the service over again.

Still failing? Use a **backup model**. A simpler answer now can beat a perfect answer never.

---

## Break it, then fix it

A server can pick up the phone and never speak.

<!-- run -->
```bash
python lesson-03-cost-speed-and-model-choice/demo/no_answer.py
```

**You should see:**

```text
asking ...
no answer after 2 seconds, so I moved on
```

1. Open `lesson-03-cost-speed-and-model-choice/demo/no_answer.py`. Change `TIMEOUT = 2` to `TIMEOUT = None`. Save, and run it.
2. Watch it hang. It would wait forever. Press **Ctrl+C** to stop it. (On Windows, if that does nothing, close the terminal.)
3. Put the `2` back.

One missing number can freeze a whole app.

## Lab (18 min)

**Your job:** Work out the monthly cost at three sizes, then build a client with retries and a backup.

Copy the two half-done files:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-03-cost-speed-and-model-choice/practice/client.py lesson-03-cost-speed-and-model-choice/practice/plan_cost.py my-work/` | `Copy-Item lesson-03-cost-speed-and-model-choice/practice/client.py,lesson-03-cost-speed-and-model-choice/practice/plan_cost.py my-work/` |

**First, the bill.** Open `my-work/plan_cost.py`:

- [ ] **Gap 1:** the cost of one call.

```bash
python my-work/plan_cost.py
```

**You should see:** three monthly costs. The smallest is $10.35.

**Then, the client.** Open `my-work/client.py`:

- [ ] **Gap 1:** the time limit.
- [ ] **Gap 2:** the wait before the next try, with a random part.

```bash
python my-work/client.py
```

**You should see:** three calls to `main`, two waits between them, then one call to `backup` and an answer.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 3` | `make my-check LESSON=3` |

**You should see:**

```text
Lesson 3 - Cost, Speed & Model Choice
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker fakes a good day, a busy day, a slow day and a terrible day. It doesn't really wait, so it's quick.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search each file for `____` |
| The cost is far too big | The price is per million tokens | Divide by 1,000,000 at the end |
| `TypeError: unsupported operand` | You're doing math with something that isn't a number | The wait must be a number: a power of 2, plus `random.random()` |
| It never reaches `backup` | It only ever tries one model | Put back the `for model in models:` line |

## Self-check

1. Why add a random wait between retries?
2. Where do you find current prices?

<details><summary>Answers</summary>

1. So all clients do not retry at the same moment.
2. On the provider's own price page, on the day you plan.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Use the truck and the letter. Then ask: "What should an app do when nobody picks up?"

## Your win

**You can plan a bill.** Next: stop saying "looks good to me."

Go to **[Lesson 4: Testing & Judging LLM Answers](../lesson-04-testing-and-judging-answers/README.md)**.

---

📚 Part of **LLMs for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.

# Lesson 4: Testing & Judging LLM Answers

30 minutes · free and offline, on your own computer

> **Core idea:** If you can't score it, you can't trust it.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** Why add a random wait between retries? *(So all clients do not retry at the same moment.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

A teacher reads three essays and says the class is fine. There are 3,000 essays. She needs an answer key and a
grading guide.

**Your station:** the fourth one. You **grade the answers**.

```text
predict the next word -> ask with a form -> price and protect the call -> [GRADE THE ANSWERS]
```

**Three steps today:**

1. **Check the form:** complete and valid
2. Grade the quality with a clear guide
3. Run it on every change

## Your 30 minutes

| Section | Time |
|---|:-:|
| 1. Why Eyes Fail | 4 min |
| 2. Checks That Never Change Their Mind | 4 min |
| 3. One Model Grades Another | 4 min |
| 4. Lab and checkpoint | 18 min |

---

## 1. Why Eyes Fail (4 min)

You changed the prompt to sound friendlier. You read two answers, and both look good.

**Guess first:** both answers sound friendly. Is the price right in both?

<!-- run -->
```bash
python lesson-04-testing-and-judging-answers/demo/eyes_fail.py
```

**You should see:**

```text
v1: A cat adoption is $80.
v2: A cat adoption is $60. What a deal!
the handbook says: $80
```

The second one is wrong by $20, and it sounds happier about it. Three things break when you change a prompt, and eyes miss them:

- **The form:** a box is missing, or it isn't JSON anymore.
- **The facts:** a number changed.
- **The missing part:** it forgot to say something important.

When something used to work and now it doesn't, that's a **regression**.

## New words

| Word | Plain words |
|---|---|
| **Eval** | A test for AI answers |
| **Golden set** | Questions with trusted answers |
| **Rubric** | A grading guide |

One more, for later in this lesson: **Regression**: something that used to work and broke.

## 2. Checks That Never Change Their Mind (4 min)

A **golden set** is a short list of questions with answers you trust. Ours is in `data/golden.jsonl`. Each row says what a good
reply must include.

**Guess first:** five replies. How many are fully right?

<!-- run -->
```bash
python lesson-04-testing-and-judging-answers/demo/fixed_checks.py
```

**You should see:**

```text
open       form ok   fact ok
cat-price  form ok   fact BAD
meet       form BAD  fact ok
rabbits    form ok   fact ok
bring      form ok   fact BAD
```

These checks are plain code. They're free and fast, and they say the same thing every time. Start here, always.

A check like "must include `$80`" is simple, and that's the point. Anyone can read it and agree.

## 3. One Model Grades Another (4 min)

Some things are hard to check with plain code, like "Is it clear and kind?" You can ask a second model to grade the
answers. It needs a **rubric**, which is a grading guide:

| Score | Meaning |
|:-:|---|
| **3** | Right, clear and complete |
| **2** | Right, but something is missing |
| **1** | Wrong, or confusing |

Keep the range small. Nobody can say what makes a 71 different from a 73.

Then check the judge. A person grades a few of the same answers:

**Guess first:** how often will the person and the model agree?

<!-- run -->
```bash
python lesson-04-testing-and-judging-answers/demo/check_the_judge.py
```

**You should see:**

```text
they agree on 3 of 5
look again: cat-price (person 1, judge 3)
look again: bring (person 1, judge 2)
```

The judge gave a 3 to the wrong price. It liked the tone. **Never let a judge model replace your fact checks.**

---

## Break it, then fix it

This demo tests a prompt against the golden set:

<!-- run -->
```bash
python lesson-04-testing-and-judging-answers/demo/change_prompt.py
```

**You should see:**

```text
form:  5 / 5
facts: 5 / 5
```

1. Open `lesson-04-testing-and-judging-answers/demo/change_prompt.py`. Delete the line `Always name the source.` Save, and run it.

**You should see:**

```text
form:  0 / 5
facts: 5 / 5
```

The facts are fine. The form broke, because every reply lost its source. Now you know **which** test dropped, so you know where to look.

2. Put the line back.

## Lab (18 min)

**Your job:** Run an offline test set on saved answers and log three scores.

Your team wrote a friendlier prompt, v2. Should you ship it? Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-04-testing-and-judging-answers/practice/run_evals.py my-work/` | `Copy-Item lesson-04-testing-and-judging-answers/practice/run_evals.py my-work/` |

Open `my-work/run_evals.py`, and fill the three gaps:

- [ ] **Gap 1:** the boxes a good reply has.
- [ ] **Gap 2:** the fact check.
- [ ] **Gap 3:** which scores went down.

```bash
python my-work/run_evals.py
```

**You should see:** three scores for v1, three for v2, and the names of the ones that dropped. Look at `quality`. It didn't
move at all. If you had trusted only the judge, you would have shipped wrong prices.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 4` | `make my-check LESSON=4` |

**You should see:**

```text
Lesson 4 - Testing & Judging LLM Answers
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

In a real project, this script runs on every change, like the pipeline in the DevOps course.

Then run the finish line for the whole course:

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make ready` | `python course.py ready` |

Every line should say `[OK]`.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| `KeyError` | The dictionary has no such name | Look up the golden row by its id first, then ask for `must_include` |
| `form` is 0.0 | No reply matched the shape you asked for | Compare your set in gap 1 with one line of `data/answers_v1.jsonl` |
| `dropped` lists everything | Every score counts as a drop | Keep a name only when the new score is lower than the old one |

## Self-check

1. Can the judge model be wrong?
2. When do you run the tests again?

<details><summary>Answers</summary>

1. Yes. Compare it with a person on a sample.
2. When the prompt, the model, or the data changes.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Show them the two prices from section 1. Ask how they would catch that in 3,000 answers.

## Your win

**You can prove it works.** Next course: RAG for AI/ML Systems.

Bring your own project to the **[capstone](../docs/CAPSTONE.md)**.

---

📚 Part of **LLMs for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.

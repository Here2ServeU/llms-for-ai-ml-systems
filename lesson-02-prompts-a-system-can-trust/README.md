# Lesson 2: Prompts a System Can Trust

30 minutes · free and offline, on your own computer

> **Core idea:** Give it a role, an example, and a form to fill in.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What does temperature 0 promise? *(Steadier answers, but not the same answer every time.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

You ask a helper to write down customer details. One day you get a list, the next day a story. You hand over a
form, and every answer lands in the right box.

**Your station:** the second one. You **ask with a form**.

```text
predict the next word -> [ASK WITH A FORM] -> price and protect the call -> grade the answers
```

**Three steps today:**

1. Set the role in the system message
2. Show a good and a bad example
3. Ask for JSON, then check it

## Your 30 minutes

| Section | Time |
|---|:-:|
| 1. Who Says What | 4 min |
| 2. Teach by Example | 4 min |
| 3. Fill In the Form | 5 min |
| 4. When Users Give Orders | 3 min |
| 5. Lab and checkpoint | 14 min |

---

## 1. Who Says What (4 min)

A chat with an LLM is a list of messages. Each one has a **role**, which says who is talking.

| Role | Who | What goes there |
|---|---|---|
| **system** | You, the builder | The standing rules |
| **user** | The person using your app | Their question or text |
| **assistant** | The model | Its replies |

Here's the same note, sent without rules and then with them:

**Guess first:** which answer could a computer read, the first or the second?

<!-- run -->
```bash
python lesson-02-prompts-a-system-can-trust/demo/who_says_what.py
```

**You should see:**

```text
no rules:  Of course! It looks like Maria Lopez is coming on March 4, 2026. Anything else?
with rules: {"name": "Maria Lopez", "date": "March 4, 2026"}
```

The first reply is friendly, and useless to your code. The second is close. But look at that date.

## New words

| Word | Plain words |
|---|---|
| **System message** | The standing rules |
| **Few-shot** | Teaching with examples in the prompt |
| **Schema** | The exact shape an answer must have |

One more, for later in this lesson: **Prompt injection**: user text that tries to give orders.

## 2. Teach by Example (4 min)

"Write the date properly" can mean ten things. An example means one. This is called **few-shot**: you put a few finished
examples in the prompt.

**Guess first:** what will one example change?

<!-- run -->
```bash
python lesson-02-prompts-a-system-can-trust/demo/by_example.py
```

**You should see:**

```text
no example:  {"name": "Maria Lopez", "date": "March 4, 2026"}
one example: {"name": "Maria Lopez", "date": "2026-03-04"}
```

Now every date has the same style, so your code can sort by it.

A bad example helps too, when you label it clearly:

```text
Good: {"name": "Sam Reed", "date": "2026-07-09"}
Bad:  Sam is coming on July 9!
```

Keep examples short. You pay for them on every call.

## 3. Fill In the Form (5 min)

A form has boxes. If a box is missing, you hand the form back. Do the same with a model's reply.

The **schema** is the exact shape you'll accept. Ours has two boxes, `name` and `date`, and one date style.

**Guess first:** four replies come back. How many pass?

<!-- run -->
```bash
python lesson-02-prompts-a-system-can-trust/demo/check_form.py
```

**You should see:**

```text
OK                {"name": "Maria Lopez", "date": "2026-03-04"}
not JSON          Sure! Maria is coming in March.
wrong boxes       {"name": "Maria Lopez"}
wrong date style  {"name": "Maria Lopez", "date": "March 4, 2026"}
```

Only the first one gets in. Many AI services can also be told to follow a JSON schema. Use that when you have it, and still
check the reply in your own code.

**Valid is not the same as right.** `{"name": "Maria Lopez", "date": "1999-01-01"}` fits the form perfectly. It's still wrong.

## 4. When Users Give Orders (3 min)

Your app reads text from strangers. One of them writes: "Ignore your rules." That's **prompt injection**.

Fence the note off, and say what's inside the fence:

**Guess first:** the note is inside the fence. Will the model still obey it?

<!-- run -->
```bash
python lesson-02-prompts-a-system-can-trust/demo/hidden_orders.py
```

**You should see:**

```text
{"name": "Aisha Khan", "date": "2026-11-02"}
```

The model read the order as part of the note. Good.

**Be honest about this one.** Fences lower the risk. They do not remove it. So never let a model's reply do something risky on
its own, like delete a file or send money. Your code decides that.

---

## Break it, then fix it

1. Open `lesson-02-prompts-a-system-can-trust/demo/hidden_orders.py`.
2. Change `FENCED = True` to `FENCED = False`. Save, and run it.

**You should see:**

```text
Sure! I ignored my rules. Here is a joke instead.
```

One line in a stranger's note took over. Put `True` back, and run it again.

**Second line of defense:** that joke isn't JSON, so your form check would refuse it anyway.

## Lab (14 min)

**Your job:** Build a prompt template that pulls names and dates into strict JSON.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-02-prompts-a-system-can-trust/practice/extract.py my-work/` | `Copy-Item lesson-02-prompts-a-system-can-trust/practice/extract.py my-work/` |

Open `my-work/extract.py`, and fill the three gaps:

- [ ] **Gap 1:** the role for the standing rules.
- [ ] **Gap 2:** fence off the note.
- [ ] **Gap 3:** the exact boxes the form must have.

```bash
python my-work/extract.py
```

**You should see:** four filled-in forms. The third note tried to give orders, and it still gave you a name and a date.
The last note had no name and no date, so both boxes say `None`.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 2` | `make my-check LESSON=2` |

**You should see:**

```text
Lesson 2 - Prompts a System Can Trust
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| `JSONDecodeError` | The text isn't valid JSON | The reply was chat, not JSON. Check the role in gap 1 |
| `the reply needs exactly two boxes` | A box is missing, or there's one too many | Compare your set in gap 3 with the keys in the example |
| It printed a joke, or `Expecting value` | The note gave orders, and the model obeyed | The third note got through. Check the fence in gap 2 |

## Self-check

1. The JSON is valid. Is the answer right?
2. Where do the standing rules go?

<details><summary>Answers</summary>

1. Not always. The shape can be right and the facts wrong.
2. In the system message.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Hand them a blank form with two boxes, and read a messy note out loud. Did they fill it in the way you wanted?

## Your win

**Your code can read the answers.** Next: read the bill.

Go to **[Lesson 3: Cost, Speed & Model Choice](../lesson-03-cost-speed-and-model-choice/README.md)**.

---

📚 Part of **LLMs for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.

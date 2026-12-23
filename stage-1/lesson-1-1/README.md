# Lesson 1.1: How LLMs Actually Work

**Stage 1: How LLMs Actually Work** · 30 minutes · free and offline, on your own computer

> **Core idea:** It doesn't know the answer. It predicts it.

**Remember this?** What does Python give you that a phone doesn't? *(A place to test an idea and read the result.)*

## The story

Your phone suggests the next word while you text. Sometimes it is perfect. Sometimes it is silly. An LLM does
the same job with far more practice.

## The three steps

| Step | What you do |
|---|---|
| **1. Split it** | Text becomes tokens |
| **2. Predict it** | Score what could come next and pick one |
| **3. Repeat it** | Add the token and go again |

## New words

| Word | Plain words |
|---|---|
| **LLM** | A model trained to predict text |
| **Token** | A small piece of text |
| **Context window** | How much it can read at once |
| **Temperature** | How much chance goes into the pick |

## Your 30 minutes

| Section | Time |
|---|:-:|
| 1. Next-Word Prediction | 4 min |
| 2. Tokens and Context | 5 min |
| 3. Temperature, top_p, and Seed | 4 min |
| 4. Build Around It | 3 min |
| 5. Lab and checkpoint | 14 min |

---

## 1. Next-Word Prediction (4 min)

Type "See you" on your phone, and it may offer "soon". It isn't reading your mind. It has seen "see you soon" many times.

Let's build that helper in a few lines. It reads some short sentences and counts which word comes next.

**Guess first:** after "the cat sat on the", which word is most likely?

<!-- run -->
```bash
python stage-1/lesson-1-1/demo/next_word.py
```

**You should see:**

```text
the cat sat on the ...
  mat    50%
  chair  25%
  moon   25%
```

**Why it works:** "mat" came up most, so it gets the highest chance. Notice "moon". Nobody sits on the moon, but the text
said it once, so it has a chance too.

An LLM does this with far more practice, and it looks at much more than two words. But the job is the same: **pick a likely
next piece**. "Likely" and "true" are not the same thing. That's why it can sound sure and still be wrong.

## 2. Tokens and Context (5 min)

An LLM doesn't read letters or whole words. It reads **tokens**, which are small pieces. Short words are often one token.
Long or rare words are split.

<!-- run -->
```bash
python stage-1/lesson-1-1/demo/count_tokens.py
```

**You should see:**

```text
 4 tokens  The | cat | sat | .
 4 tokens  Unbe | liev | able | !
 8 tokens  Vacc | inat | ions | are | impo | rtan | t | .
```

This is a practice tokenizer, with simple rules. Real ones learn their pieces from huge amounts of text, so their counts
differ. The idea is the same.

Tokens matter for two reasons:

| Why | What it means for you |
|---|---|
| **You pay by the token** | Longer text costs more. You'll do that math in Lesson 2.2 |
| **The window has a limit** | The **context window** is how much the model can read at once: your rules, the chat and the answer |

When the window is full, something has to go. Some apps cut the oldest text. Others return an error. If your rules were at the
start, they may be the part that gets cut.

## 3. Temperature, top_p, and Seed (4 min)

The model gives each possible next token a score. **Temperature** decides how those scores turn into chances.

<!-- run -->
```bash
python stage-1/lesson-1-1/demo/temperature.py
```

**You should see:**

```text
temperature 0
  chances: mat 100%  chair 0%  sofa 0%  moon 0%
  picks:   mat mat mat mat mat mat mat mat mat mat
temperature 0.7
  chances: mat 73%  chair 17%  sofa 9%  moon 1%
  picks:   mat mat mat mat chair mat chair mat mat mat
temperature 1.2
  chances: mat 55%  chair 24%  sofa 16%  moon 5%
  picks:   chair mat mat mat chair chair sofa mat mat mat
```

| Setting | What it does |
|---|---|
| **Temperature 0** | Takes the top score. Steady |
| **Higher temperature** | Gives the others a better chance. More surprise |
| **top_p** | Keeps only the likeliest choices, until their chances add up to a limit you set |
| **Seed** | Starts the dice from the same place, so a run is easier to repeat |

**Watch out:** on a real service, temperature 0 is steadier, but it is not a promise. Tiny differences inside the
computers can still change a word.

## 4. Build Around It (3 min)

Most code gives the same answer every time. `2 + 2` is always 4. An LLM is a part that doesn't always answer the same way.

So you build around it, the way a shop plans for a delivery that may be late:

- **Check** the answer before you use it. (Lesson 2.1)
- **Plan** for slow or failed calls. (Lesson 2.2)
- **Test** with a score, not a feeling. (Lesson 3.1)

---

## Break it, then fix it

1. Run the window demo. The window holds 30 tokens, and the text fits:

<!-- run -->
```bash
python stage-1/lesson-1-1/demo/window.py
```

**You should see:**

```text
19 tokens sent, 19 kept
the model sees: Rule : never share a home addr ess . Hello , I am call ing about Pepp er .
```

2. Open `stage-1/lesson-1-1/demo/window.py`. Change `WINDOW = 30` to `WINDOW = 10`. Save, and run it again.

**What happened?** The rule about the home address is gone. The model never sees it, and nothing warns you.

3. Now fix it by sending less. Shorten the second sentence in `TEXT` to `Is Pepper here?`, and set `WINDOW` to 15. The rule is back.

Put the file back the way it was when you're done.

## Lab (14 min)

**Your job:** Count tokens offline, then compare saved answers at temperatures from 0.0 to 1.2.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp stage-1/lesson-1-1/practice/steady.py my-work/` | `Copy-Item stage-1/lesson-1-1/practice/steady.py my-work/` |

Open `my-work/steady.py`, and fill the three gaps marked `____`:

- [ ] **Gap 1:** count the tokens in each prompt.
- [ ] **Gap 2:** work out how steady the answers are.
- [ ] **Gap 3:** find the steadiest temperature.

The saved answers are in `data/answers_by_temperature.json`. Each temperature has ten.

```bash
python my-work/steady.py
```

**You should see:** the token counts, then a percentage for each temperature. The percentage goes down as the temperature goes up.

## Checkpoint

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make my-check LESSON=1.1` | `python course.py my-check 1.1` |

**You should see:**

```text
Lesson 1.1 - How LLMs Actually Work
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | Do this |
|---|---|
| `NameError: name '____' is not defined` | A gap is still there. Search the file for `____` |
| `FileNotFoundError: data/prompts.json` | You're in the wrong folder. Run it from the course folder |
| `No module named 'lab'` | Same fix: run it from the course folder |
| Every steadiness is 10.0 | You have the top count. Divide it by how many answers there are |

## Self-check

1. Does temperature 0 promise the same answer every time?
2. Why can it sound sure and be wrong?

<details><summary>Answers</summary>

1. No. It is steadier, but not a promise.
2. It picks likely words. It does not check facts.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Try the phone. Ask your friend to guess the next word of three sentences, and count how often they agree with you.

## Your win

**You know what is inside.** Next: get answers your code can use.

Go to **[Lesson 2.1: Prompts a System Can Trust](../../stage-2/lesson-2-1/README.md)**.

---

📚 Part of **LLMs for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.

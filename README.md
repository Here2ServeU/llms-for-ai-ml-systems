# LLMs for AI/ML Systems

**By the end, you explain how an LLM predicts tokens, write prompts that return reliable JSON, work out what a call costs, and test answers fairly.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free and offline once you're set up. No AI account and no API key.

## Start here

You need no IT experience. Never opened a terminal? START-HERE shows you how.

1. **Watch the setup video for your computer.** Only that one. Pause when you need to, and type along.
   - Mac: [Install Git, Python and VS Code on a Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) <!-- TODO: swap in Emmanuel's own T2S Mac video -->
   - Windows: [Install Git, Python and VS Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) <!-- TODO: swap in Emmanuel's own T2S Windows video -->
2. Follow **[START-HERE.md](START-HERE.md)**. You'll meet the terminal, and download the course.
3. Open **[Lesson 1](lesson-01-how-llms-actually-work/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The promise

> By the end, you explain how an LLM predicts tokens, write prompts that return reliable JSON, work out what a call costs, and test answers fairly.

## The one picture

**It is the word helper on your phone, with far more practice.**

| Your phone's word helper | An LLM | Lesson |
|---|---|:-:|
| It splits what you type | Text becomes tokens | 1 |
| It guesses the next word | It scores what could come next, and picks one | 1 |
| You tell it what you want | A prompt with rules, an example and a form | 2 |
| It uses a little battery | Each call costs money and time | 3 |
| You read before you send | You test the answers before you ship | 4 |

## The journey: 4 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| 1 | [How LLMs Actually Work](lesson-01-how-llms-actually-work/README.md) | *It doesn't know the answer. It predicts it.* | `steady.py` | 30 min |
| 2 | [Prompts a System Can Trust](lesson-02-prompts-a-system-can-trust/README.md) | *Give it a role, an example, and a form to fill in.* | `extract.py` | 30 min |
| 3 | [Cost, Speed & Model Choice](lesson-03-cost-speed-and-model-choice/README.md) | *Don't send a truck to deliver a letter.* | `plan_cost.py`, `client.py` | 30 min |
| 4 | [Testing & Judging LLM Answers](lesson-04-testing-and-judging-answers/README.md) | *If you can't score it, you can't trust it.* | `run_evals.py` | 30 min |

**30 + 30 + 30 + 30 = 120 minutes.** Setup and the Terminal Bridge are outside the clock.
Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## What this course is, and isn't

This course teaches how to use an LLM inside a system, and how to check its answers.

**Not yet:** training an LLM from scratch, the math inside a transformer, fine-tuning, RAG and agents.

## What you'll be able to do

- Count tokens and find the steadiest setting
- Get answers in a form your code can trust
- Price an AI service and keep it running
- Score answers and catch what broke

## Check your work

| Command | Shortcut, if you have `make` | What it tells you |
|---|---|---|
| `python course.py check` | `make check` | Does the course work on this computer? |
| `python course.py my-check` | `make my-check` | A score for your own work, with hints |
| `python course.py ready` | `make ready` | Have you finished every lab? |

You save your files in [my-work/](my-work/README.md). Try each lab before you open [solutions/](solutions/README.md).

**No real AI calls.** A small pretend model gives the answers, so every lab is free and gives the same result each time.
Its rules copy how real models often behave. A real model is less predictable, which is why Lesson 4 is about testing.

## Learn together

It's more fun with someone beside you. See [LEARN-TOGETHER.md](LEARN-TOGETHER.md).

## Where this course fits

This is **course 6 of 12**. It's the second specialty. Python basics help. Take this one before RAG.

| # | Course | |
|:-:|---|---|
| 1 | [Linux for AI/ML Systems](https://github.com/Here2ServeU/linux-for-ai-ml-systems) | Foundation |
| 2 | [Python for AI/ML Systems](https://github.com/Here2ServeU/python-for-ai-ml-systems) | Foundation |
| 3 | [DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems) | Foundation |
| 4 | [Cloud for AI/ML Systems](https://github.com/Here2ServeU/cloud-for-ai-ml-systems) | Foundation |
| 5 | [Kubernetes for AI/ML Systems](https://github.com/Here2ServeU/kubernetes-for-ai-ml-systems) | Specialty |
| **6** | **LLMs for AI/ML Systems** | **You are here** |
| 7 | [RAG for AI/ML Systems](https://github.com/Here2ServeU/rag-for-ai-ml-systems) | Specialty |
| 8 | [ML and GPUs for AI/ML Systems](https://github.com/Here2ServeU/ml-and-gpus-for-ai-ml-systems) | Specialty |
| 9 | [MLOps for AI/ML Systems](https://github.com/Here2ServeU/mlops-for-ai-ml-systems) | Specialty |
| 10 | [AI Agents for AI/ML Systems](https://github.com/Here2ServeU/ai-agents-for-ai-ml-systems) | Specialty |

It leads to **Zero to AI Ch 16** and **ARK Lesson 09**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**

# LLMs for AI/ML Systems

**By the end, you explain how an LLM predicts tokens, write prompts that return reliable JSON, work out what a call costs, and test answers fairly.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free and offline once you're set up. No AI account and no API key.

## Start here

1. **Watch one setup video.** It installs Git, Python and VS Code: **[Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0)** · **[Windows](https://www.youtube.com/watch?v=f091sbQSv7I)**
2. Follow **[START-HERE.md](START-HERE.md)** to download the course and build your box.
3. Open **[Lesson 1.1](stage-1/lesson-1-1/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The one picture

**It is the word helper on your phone, with far more practice.**

| Your phone's word helper | An LLM | Lesson |
|---|---|:-:|
| It splits what you type | Text becomes tokens | 1.1 |
| It guesses the next word | It scores what could come next, and picks one | 1.1 |
| You tell it what you want | A prompt with rules, an example and a form | 2.1 |
| It uses a little battery | Each call costs money and time | 2.2 |
| You read before you send | You test the answers before you ship | 3.1 |

## The journey: 3 stages, 4 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| | **Stage 1: How LLMs Actually Work** | | | **30 min** |
| 1.1 | [How LLMs Actually Work](stage-1/lesson-1-1/README.md) | *It doesn't know the answer. It predicts it.* | `steady.py` | 30 min |
| | **Stage 2: Build With It** | | | **60 min** |
| 2.1 | [Prompts a System Can Trust](stage-2/lesson-2-1/README.md) | *Give it a role, an example, and a form to fill in.* | `extract.py` | 30 min |
| 2.2 | [Cost, Speed & Model Choice](stage-2/lesson-2-2/README.md) | *Don't send a truck to deliver a letter.* | `plan_cost.py`, `client.py` | 30 min |
| | **Stage 3: Test It & make ready** | | | **30 min** |
| 3.1 | [Testing & Judging LLM Answers](stage-3/lesson-3-1/README.md) | *If you can't score it, you can't trust it.* | `run_evals.py` | 30 min |

Setup time is separate. Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## Check your work

| Command | Windows, or no `make` | What it tells you |
|---|---|---|
| `make check` | `python course.py check` | Does the course work on this computer? |
| `make my-check` | `python course.py my-check` | A score for your own work, with hints |
| `make ready` | `python course.py ready` | Have you finished every lab? |

You save your files in [my-work/](my-work/README.md). Try each lab before you open [solutions/](solutions/README.md).

**No real AI calls.** A small pretend model gives the answers, so every lab is free and gives the same result each time.
Its rules copy how real models often behave. A real model is less predictable, which is why Lesson 3.1 is about testing.

## Learn together

It's more fun with someone beside you. See [LEARN-TOGETHER.md](LEARN-TOGETHER.md).

## Where this course fits

This is **course 6 of 12**. It's the second specialty. Python basics help. Take this one before RAG.

| # | Course | |
|:-:|---|---|
| 1 | [Linux for AI/ML Systems](https://github.com/Here2ServeU/linux-for-ai-ml-systems) | Foundation |
| 2 | [Python for AI/ML Systems](https://github.com/Here2ServeU/python-for-ai-ml-systems) | Foundation |
| 3 | [DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems) | Foundation |
| 4 | Cloud for AI/ML Systems | Foundation |
| 5 | Kubernetes for AI/ML Systems | Specialty |
| **6** | **LLMs for AI/ML Systems** | **You are here** |
| 7 | RAG for AI/ML Systems | Specialty |
| 8 | ML and GPUs for AI/ML Systems | Specialty |
| 9 | MLOps for AI/ML Systems | Specialty |
| 10 | AI Agents for AI/ML Systems | Specialty |

It leads to **Zero to AI Ch 16** and **ARK Lesson 09**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**

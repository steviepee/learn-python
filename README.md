# learn-python

A `/teach` teaching workspace for learning Python, aimed at becoming employable as a
backend developer. See [MISSION.md](./MISSION.md) for the goal that drives
every lesson in here.

This is not a tutorial repo you read front to back. It is a stateful workspace: lessons are
generated one at a time, based on what has actually been demonstrated so far.

**Read [HOWTO.md](./HOWTO.md) before your first lesson.** This file covers what to run; that one
covers how to work so the material actually sticks, which is the part that decides whether this
succeeds.

## Quick start

Read the lesson, then do its exercises. Both halves matter — the reading alone does not stick.

```bash
# 1. Read the lesson (opens in your browser)
explorer.exe "$(wslpath -w ~/learn-python/lessons/0001-names-not-boxes.html)"

# 2. Do the exercises
cd ~/learn-python/exercises/0001-names-and-mutation
pytest -q
```

The first `pytest` run fails everything. That is correct — every function is a stub. Open
`exercises.py`, implement each one, and re-run until green.

If `explorer.exe` fails (it is unreliable across the WSL filesystem boundary), serve the
files instead:

```bash
cd ~/learn-python && python3 -m http.server 8000
# then open http://localhost:8000/lessons/0001-names-not-boxes.html
```

## The loop

1. **Read the lesson.** Commit to an answer on each quiz *before* revealing it. Guessing wrong
   and then getting feedback is what builds retention; skimming to the explanation does not.
2. **Do the exercises** until `pytest -q` is green. Do not read the test file first.
3. **Tell Claude you are done.** This step is not optional bookkeeping — a learning record gets
   written from what you actually demonstrated, and that sets the next lesson's difficulty.
4. **Wait.** Do not run lessons back to back. The next lesson opens by testing you on this one
   from memory, and that retrieval only works if there is a gap to forget across.

## Resuming in a new session

In a new terminal, or after `/clear`:

```bash
cd ~/learn-python
/teach
```

No argument needed — the workspace already knows the topic. Claude re-reads
[MISSION.md](./MISSION.md), [NOTES.md](./NOTES.md), and [learning-records/](./learning-records/)
to work out where you are. Those files are the memory that survives the model forgetting
everything between sessions.

Within a single session there is no need to re-invoke `/teach`. Just talk: paste a failing
test, ask why something behaves the way it does, or ask for the next lesson.

## Layout

| Path | What it holds |
| --- | --- |
| [MISSION.md](./MISSION.md) | Why this is being learned. Every teaching decision traces back here. |
| [RESOURCES.md](./RESOURCES.md) | Vetted external sources, plus a `## Gaps` list of what is still missing. |
| [HOWTO.md](./HOWTO.md) | How to work so the learning sticks. Method, cadence, anti-patterns. |
| [NOTES.md](./NOTES.md) | Stated preferences, prior knowledge, and teaching decisions. |
| [lessons/](./lessons/) | `NNNN-slug.html` — self-contained interactive lessons. Read once. |
| [reference/](./reference/) | Cheat sheets. The compressed essence of lessons, built to print and re-scan. Read fifty times. |
| [exercises/](./exercises/) | `NNNN-slug/` — pytest exercises matching each lesson. The feedback loop. |
| [learning-records/](./learning-records/) | `NNNN-slug.md` — what has been demonstrated, and what it implies for what to teach next. |
| [assets/](./assets/) | Shared components every lesson reuses: `lesson.css`, `quiz.js`. |

Lessons, exercises, and learning records share a four-digit sequence. Reference sheets are
named by topic instead, since they outlive the lesson that produced them.

## Conventions

- **Reference sheets are the durable artifact.** Lessons are consumed once; reference sheets
  are returned to. Anything worth re-reading belongs in `reference/`.
- **Components get reused, not re-inlined.** Before a new lesson is written, `assets/` is read
  first. Anything a second lesson would duplicate becomes a component there.
- **The quiz widget allows one attempt per question, by design.** Committing before feedback is
  the mechanism. It should not be "fixed" into a retry-until-correct widget.
- **`GLOSSARY.md` does not exist yet.** Terms are promoted only once they can be used correctly,
  not when they are first introduced.
- **Learning records are superseded, not deleted.** When an understanding turns out to be wrong,
  the old record is marked `Status: superseded by LR-NNNN`. The history is signal.

## Requirements

- Python 3.10+ (`python3` — 3.10.12 here)
- `pytest`
- A browser for the lesson files

# How to get the most out of this

[README.md](./README.md) tells you which commands to run. This file tells you how to work so
that the learning actually sticks — which, per [MISSION.md](./MISSION.md), is the whole point.

Read it once now, then skim the [Anti-patterns](#anti-patterns) table whenever a session feels
like it went badly.

---

## 1. The one idea everything else follows from

There are two different things that both feel like "knowing" something:

- **Fluency strength** — you can retrieve it right now, while the material is in front of you.
- **Storage strength** — you can retrieve it in three months, cold, with no cues.

They are not the same, and **fluency is actively misleading**. Following a tutorial produces
enormous fluency: everything makes sense, nothing is confusing, you feel competent. Then it
evaporates, because nothing about that process required your brain to retrieve anything.

This is almost certainly what happened on your previous attempts at Python. It was not a
discipline problem and it was not an aptitude problem. The method produces the feeling of
learning and very little of the substance.

**The practical consequence: the moves that build storage strength feel worse than the moves
that don't.** Struggling to recall feels like failing. Being quizzed on last week's lesson feels
like being caught out. Re-reading a clear explanation feels great and does almost nothing. If a
study session felt smooth and satisfying, be suspicious of it.

You will need to trust this against your instincts for a few weeks, until the first delayed
recall test comes back better than you expected.

---

## 2. Lessons

**Answer before you read.** Every lesson opens with a commit-to-an-answer quiz placed *before*
the explanation. This is not a warm-up. A wrong guess followed by the correct answer produces
markedly better retention than reading the correct answer first — the failed retrieval attempt
is what prepares your brain to encode the correction.

So: actually click a button. Do not scroll to the explanation "just to check first."

**Guessing wrong is the good outcome, not the bad one.** If you get every quiz right instantly,
the lesson was pitched too easy and I need to know that.

**Read once, then stop re-reading.** Lessons are designed to be consumed once. If you find
yourself re-reading a lesson to revise, that is what [reference/](./reference/) is for. Re-reading
is the highest-fluency, lowest-storage activity there is.

**One sitting, one lesson.** They are deliberately short — that is a working-memory constraint,
not a lack of content. Doing three in a row does not triple what you retain; it mostly wastes
lessons two and three.

---

## 3. Exercises

**Do not read the test file first.** The docstrings in `exercises.py` are the complete spec. The
tests exist to catch you out on exactly the thing the lesson was about. Reading them first turns
a retrieval exercise into a copying exercise.

**Struggle for ten to fifteen minutes before asking for help.** Productive struggle is where the
encoding happens. Past roughly fifteen minutes it stops being productive and turns into
frustration plus reinforcement of the wrong model — that is the point to ask, not before.

**Predict the failure before you run `pytest`.** Every time. Say out loud, or type in chat, what
you expect to happen. Then run it. The gap between prediction and reality is the single highest-value
signal available to you, and it is free.

**Get it green, then ask what a senior developer would say.** Passing tests is the floor, not the
ceiling. Once you are green, paste your implementation and ask me to critique it for idiom. This
is how you learn what "Pythonic" means in a way that no amount of reading achieves.

**Re-do old exercises cold.** A week after finishing a lesson, `git stash` your solutions — or just
delete the function bodies — and do them again from scratch. Re-solving beats re-reading, by a lot.

---

## 4. Using me without hollowing out the learning

This is the most important section, and the one with the least obvious advice.

You are trying to learn to write Python **while sitting next to something that writes Python
instantly and for free**. That is a genuine hazard, and it is entirely new — your mission
explicitly says success means writing code without copying from a tutorial *or an LLM*. If you
let me autocomplete your way through the exercises, you will finish the course with a workspace
full of green tests and no ability, and it will not be obvious until you try to work unaided.

Handle it by being deliberate about what you ask for.

**Ask for hints in tiers.** Say which you want:

| Tier | Ask for | Gives you |
| --- | --- | --- |
| 1 | *"Nudge me"* | One sentence pointing at what to reconsider. No code. |
| 2 | *"Explain the concept"* | The underlying idea, worked on a **different** example than your exercise. |
| 3 | *"Show me"* | A worked solution with reasoning. Use last, and then re-do it from scratch tomorrow. |

Start at tier 1. Most of the time it is enough, and it leaves the retrieval work with you.

**Make me quiz you rather than tell you.** "Quiz me on lesson 1" or "ask me three questions about
mutable defaults" is worth several times more than "explain mutable defaults again."

**Use me as a rubber duck, in the correct direction.** Explain *your* reasoning to me and let me
find the flaw. Articulating a half-formed model is itself a retrieval exercise, and it surfaces
misconceptions that silently reading never would.

**Never paste an error without first predicting the cause.** Even a wrong guess, stated first,
changes what you get out of the answer.

**Do not let me write code you have not yet been taught to write.** If you ask me to build
something for the workspace and I hand back a decorator or a context manager you have not covered,
that is a signal to ask for a lesson, not to paste it in and move on.

The rule of thumb: **ask me to make the work harder in a useful way, not easier.**

---

## 5. Cadence

Spacing is doing real work here. Rough shape that fits around a job:

| When | What |
| --- | --- |
| Day 1 | Read the lesson. Do the exercises. Tell me you are done. |
| Day 3–4 | Next lesson. It opens with recall on the previous one — do not revise first. |
| Weekly | Skim [reference/](./reference/) sheets. Five minutes, not thirty. |
| Every few lessons | Re-do an old exercise set cold. |

**Do not revise immediately before a recall test.** Cramming right before the next lesson makes
the recall feel easy and defeats the measurement — I calibrate the next lesson on how that recall
goes, so a falsely good result gets you material you are not ready for.

**Gaps are recoverable.** If you disappear for three weeks, do not restart from lesson 1. Come
back, tell me it has been three weeks, and let the recall test find the actual damage. It is
usually less than you fear, and the forgetting-then-recovering cycle is itself good for retention.

---

## 6. What to tell me, and when

I calibrate everything on what you report. Silence makes me guess, and I will usually guess too
easy.

**Always tell me:**

- When you have finished a lesson's exercises. This triggers a learning record, which sets the
  difficulty of the next lesson.
- Which quizzes you got wrong, and **what you thought the answer was**. A wrong answer tells me
  what the misconception is; "I got it wrong" tells me almost nothing.
- How long the exercises took, roughly. Two minutes and forty minutes both mean I mis-pitched it.

**Say these in plain words, they are the calibration language:**

- *"That was too easy"* — I raise difficulty and skip ahead.
- *"That was too hard"* — I go back and rebuild the missing step.
- *"That felt easy but I could not do the exercises"* — the most useful sentence in this document.
  It means fluency without storage, and it means the lesson was passive. I change the format, not
  the topic.
- *"I do not care about this"* — motivation is not a nice-to-have here; off-mission material is
  worth cutting. Say so and I will re-scope.

**Also tell me when your goal shifts.** If you discover you want data work after all, or a specific
job posting changes what matters, say so. [MISSION.md](./MISSION.md) gets updated and a learning
record captures the change. A stale mission quietly steers every future lesson wrong.

---

## 7. Beyond the workspace

Lessons and exercises give you knowledge and skills. They cannot give you judgment — that only
comes from contact with other people's real code and real opinions.

- **Join one community and lurk at minimum.** [RESOURCES.md](./RESOURCES.md) lists vetted ones.
  Reading other beginners' questions and the answers they get is high-value and costs nothing.
- **Post your exercise solutions somewhere human occasionally.** Getting critiqued by a person who
  has no idea what lesson you are on is a different, harsher, more useful signal than I provide.
- **Start a real project earlier than feels comfortable.** Something you actually want to exist.
  Course exercises are scaffolded; real projects are where you discover which parts you only
  thought you knew.
- **Read code you did not write.** Open the source of a small library you use. Understanding
  unfamiliar Python is an explicit mission goal and it does not come from writing your own.

---

## Anti-patterns

Things that will quietly waste your time. Most of them feel productive.

| Anti-pattern | Why it fails | Do instead |
| --- | --- | --- |
| Reading the explanation before answering the quiz | Removes the retrieval attempt, which is the mechanism | Commit to an answer first, even a guess |
| Binging several lessons in one night | Retention does not scale with session length | One lesson, then a gap |
| Re-reading lessons to revise | Highest fluency, near-zero storage | Re-do exercises cold; skim reference sheets |
| Asking me for the solution at the first failure | Skips the encoding window entirely | Timebox 10–15 min, then ask for a tier-1 nudge |
| Reading the test file to see what is wanted | Turns retrieval into copying | Work from the docstring only |
| Pasting my code in without re-deriving it | Green tests, no ability, invisible until it matters | Re-do it from scratch the next day |
| Cramming before the next lesson's recall test | Corrupts the signal I calibrate on | Arrive cold, deliberately |
| Not reporting that a lesson was too easy | I keep pitching low and you stall | Say so directly |
| Waiting to feel "ready" for a real project | Readiness arrives from building, not before it | Start it badly, now |
| Silently drifting off-mission | Every future lesson aims at a goal you no longer hold | Tell me; the mission gets rewritten |





## Progress

| Lesson | Topic | Exercises | Status |
| --- | --- | --- | --- |
| [0001](./lessons/0001-names-not-boxes.html) | Names, not boxes — the data model | [15 tests](./exercises/0001-names-and-mutation/) | Not started |

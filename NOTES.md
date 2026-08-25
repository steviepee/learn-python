# Notes

Working notes and stated preferences. Referred to when designing lessons.

## Stated preferences

- **Exercise-driven first.** Asked for lessons that lead with practice rather than
  exposition. Open to read-then-build and Socratic formats later, but exercises are the
  default starting shape.
- Interested in all three teaching formats offered (exercise-driven, read-then-build,
  Socratic/live) — rotate them in rather than committing to one forever.

## Prior knowledge

- Self-described as having **dabbled in Python**: has copy-pasted scripts and worked
  through a tutorial or two, but nothing stuck. Not a total beginner; not fluent.
  Implication: skip "what is a variable", but do not assume the data model, idioms, or
  the standard library are known.

## Environment

- Python 3.10.12 at /usr/bin/python3. Note: no `match` limitations, but 3.11+ syntax
  (e.g. `ExceptionGroup`, `tomllib`) is unavailable.
- `pytest` is installed and on PATH — usable for exercise feedback loops.
- No `ipython`. Plain `python3` REPL only.

## Workspace history

- Workspace directories (lessons, reference, learning-records, assets) were created by the
  user before the first `/teach` invocation.

## Workspace extensions

- `./exercises/NNNN-<slug>/` — added beyond the standard teach-workspace layout. Programming
  needs a runnable feedback loop that HTML cannot provide, so each lesson that has practical
  work gets a matching pytest directory. Lesson HTML links to it; the tests are the automatic
  feedback loop the skill asks for.

## Teaching decisions

- Lessons lead with a commit-to-an-answer quiz before any exposition. See
  [learning-records/0001](./learning-records/0001-prior-exposure-and-mission.md) for why.
- Quiz widget allows one attempt per question by design — committing before feedback is the
  mechanism. Do not "improve" it into a retry-until-correct widget.
- `GLOSSARY.md` deliberately not created yet. The format rules say terms are promoted only once
  the user can use them correctly, and nothing has been demonstrated yet. First candidates:
  mutation, rebinding, aliasing, shallow copy.

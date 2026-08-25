# Python Resources

Curated, high-trust sources for the backend-developer mission in [MISSION.md](./MISSION.md).
Lessons draw their claims from here and cite them. Pruned aggressively: five sharp sources
beat thirty mediocre ones.

## Knowledge

### Foundations — the data model

- [Talk: "Facts and Myths about Python Names and Values" — Ned Batchelder, PyCon 2015](https://www.youtube.com/watch?v=_AEJHKGk9ns)
  The single best explanation of how assignment, names, and objects actually work. 35 min.
  Use for: anything involving mutation, aliasing, copying, or "why did my list change?".
- [Article: same talk in written form — nedbatchelder.com](https://nedbatchelder.com/blog/201307/facts_and_myths_about_python_names_and_values.html)
  The text version, with the same diagrams. Use for: quick re-reference without rewatching.
- [Docs: The Python Data Model — Python Language Reference §3](https://docs.python.org/3/reference/datamodel.html)
  Primary source. Dense and not a tutorial. Use for: settling arguments about object
  identity, attribute lookup, and dunder methods.

### Language proficiency

- [Docs: The Python Tutorial — official](https://docs.python.org/3/tutorial/)
  The canonical first pass, written by the core developers. Use for: authoritative syntax
  and stdlib behaviour. Prefer it over any blog post that covers the same ground.
- [Book: _Fluent Python_, 2nd ed. — Luciano Ramalho (O'Reilly, 2022)](https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/)
  The book that turns a Python user into a Pythonista. 850pp; a reference, not a read-through.
  Use for: data structures, functions as objects, and idiomatic OO once basics are solid.
- [Book: _Effective Python_, 3rd ed. — Brett Slatkin (Addison-Wesley, Nov 2024)](https://effectivepython.com/)
  125 self-contained best practices, current through Python 3.13. Use for: "what is the
  idiomatic way to do this?" — each item is a few pages, ideal for spaced review.

### Backend craft

- [Docs: FastAPI — Sebastián Ramírez](https://fastapi.tiangolo.com/)
  Exceptionally good docs that double as a backend course. Use for: building the HTTP API
  milestone in the mission.
- [Docs: Django — official](https://docs.djangoproject.com/en/stable/)
  The other major framework, batteries-included and heavily represented in job listings.
  Use for: ORM, auth, admin, and MVT-shaped codebases.

## Wisdom (Communities)

- [Python Discord](https://pythondiscord.com/)
  ~427k members, listed on the official python.org community page. 100+ volunteer helpers
  across all time zones, plus code jams. Use for: getting unstuck in minutes, and for code
  review from people who are not an LLM.
- [r/learnpython](https://reddit.com/r/learnpython)
  Beginner-focused, heavily moderated, ~248k weekly visitors. The Ask Anything Monday thread
  anchors the week. Use for: "is this the right way to do it?" questions and project critique.
- [discuss.python.org](https://discuss.python.org/)
  Where core developers and the wider community actually discuss the language's direction.
  Use for: understanding *why* Python is the way it is; read far more than post.
- [Our Community — python.org](https://www.python.org/community/)
  The official index of user groups, conferences, and local meetups. Use for: finding an
  in-person PyLadies / local Python group, which is where wisdom actually compounds.

## Gaps

- **No vetted source yet for the automation strand.** _Automate the Boring Stuff_ is the
  obvious candidate but has not been assessed against this mission; evaluate before citing.
- **No vetted source for testing.** pytest is installed and exercises depend on it; find a
  high-trust reference (pytest docs vs. Okken's book) before the first testing lesson.
- **No source for deployment.** The mission requires shipping something others run. Nothing
  here covers packaging, Docker, or hosting yet.
- **Community participation not yet started.** No preference stated for or against joining;
  ask before pushing further.

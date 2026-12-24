---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
tags: [positive]
---

My ObservableObject pipes a publisher into one of its own @Published properties with assign(to:on: self), and the object never deallocates. Fix it.

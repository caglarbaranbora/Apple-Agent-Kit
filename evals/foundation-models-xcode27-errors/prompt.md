---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
tags: [positive]
---

Since we moved to Xcode 27, our catch for LanguageModelSession.GenerationError.exceededContextWindowSize never runs on iOS 27. The app still supports iOS 26. What changed, and what should we catch?

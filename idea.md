Here’s a **tight, hackathon-safe plan** you can actually finish and demo cleanly in 3 hours.

---

## 🧠 Project: AI Debate Partner

### Core idea

User enters a claim → AI responds with a structured counter-argument.

---

## ⏱️ 3-Hour Plan

### ⏰ Hour 1 — Core functionality

Goal: *it works*

* Input: user claim (CLI or simple UI)
* Output:

  * stance (agree/disagree)
  * 2–3 counterpoints
  * short conclusion
* One interaction loop only

If this works, you’re already demo-ready.

---

### ⏰ Hour 2 — Make it fun + smart

Goal: *wow factor*

Add **one or two**, not all:

* tone selector (serious / sarcastic / polite)
* “steelman” mode (strongest opposing argument)
* confidence score (“How defensible is this claim?”)

---

### ⏰ Hour 3 — Polish + demo prep

Goal: *judge appeal*

* Clean prompts (consistent structure)
* Clear output formatting
* 3 prepared demo claims:

  * funny
  * controversial
  * academic
* Short README:

  * problem
  * solution
  * example

---

## 🎯 MVP Feature Checklist (do not exceed)

✅ claim input
✅ AI counter-argument
✅ structured response
❌ no accounts
❌ no web app
❌ no databases

---

## 🧾 Demo Script (30 seconds)

> “Most AI tools agree with users.
> This one challenges them.”

Type claim → instant rebuttal → laughs + nods.

---

## 🏆 Why this wins hackathons

* relatable
* interactive
* finished
* easy to understand
* looks harder than it is

## Required (core)

Python

LLM API SDK (OpenAI / Gemini / similar)

dotenv (for API keys)

## Helpful but optional

argparse (clean command-line input)

textwrap / rich (nicer output formatting)

## Not needed (don’t add)

PyGame
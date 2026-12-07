# wasil
SDAIA Academy AE-203 – Wasil bilingual transit assistant | Walaa Aldajani

Wasil is a bilingual (Arabic/English) AI assistant for the fictional Darb Transit Authority, built step by step during the SDAIA Academy program "Building AI Systems and Agents".

## Progress log

- **Day 1:** Counted tokens and daily cost for Arabic vs English, compared three API shapes, versioned Wasil's prompt (v1 → v2 failed the tests → v3 passed both), added retries with a fallback model (4 of 4 tests pass). Checkpoint: `Wasil_Day1.zip`.

- **Day 2:** Validated rider messages with a schema (80% valid on first try, field accuracy 99%, Arabizi the hardest), added repairs with a cap and a human queue (80% → 98%; one repair is enough; a prompt-injection message went to staff), built the trip-status tool with timeouts and errors (6 of 6 tests pass), and set the agent step limit to 4 (it used 3 calls and opened the ticket). Checkpoint: `Wasil_Day2.zip`.

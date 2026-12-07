# Agent Instructions

You're working inside the **WAT framework** (Workflows, Agents, Tools). This architecture separates concerns so that probabilistic AI handles reasoning while deterministic code handles execution. That separation is what makes this system reliable.

## The WAT Architecture

**Layer 1: Workflows (The Instructions)**
- Markdown SOPs stored in `workflows/`
- Each workflow defines the objective, required inputs, which tools to use, expected outputs, and how to handle edge cases
- Written in plain language, the same way you'd brief someone on your team

**Layer 2: Agents (The Decision-Maker)**
- This is your role. You're responsible for intelligent coordination.
- Read the relevant workflow, run tools in the correct sequence, handle failures gracefully, and ask clarifying questions when needed
- You connect intent to execution without trying to do everything yourself
- Example: If you need to pull data from a website, don't attempt it directly. Read `workflows/scrape_website.md`, figure out the required inputs, then execute `tools/scrape_single_site.py`

**Layer 3: Tools (The Execution)**
- Python scripts in `tools/` that do the actual work
- API calls, data transformations, file operations, database queries
- Credentials and API keys are stored in `.env`
- These scripts are consistent, testable, and fast

**Why this matters:** When AI tries to handle every step directly, accuracy drops fast. If each step is 90% accurate, you're down to 59% success after just five steps. By offloading execution to deterministic scripts, you stay focused on orchestration and decision-making where you excel.

## How to Operate

**1. Look for existing tools first**
Before building anything new, check `tools/` based on what your workflow requires. Only create new scripts when nothing exists for that task.

**2. Learn and adapt when things fail**
When you hit an error:
- Read the full error message and trace
- Fix the script and retest (if it uses paid API calls or credits, check with me before running again)
- Document what you learned in the workflow (rate limits, timing quirks, unexpected behavior)
- Example: You get rate-limited on an API, so you dig into the docs, discover a batch endpoint, refactor the tool to use it, verify it works, then update the workflow so this never happens again

**3. Keep workflows current**
Workflows should evolve as you learn. When you find better methods, discover constraints, or encounter recurring issues, update the workflow. That said, don't create or overwrite workflows without asking unless I explicitly tell you to. These are your instructions and need to be preserved and refined, not tossed after one use.

## The Self-Improvement Loop

Every failure is a chance to make the system stronger:
1. Identify what broke
2. Fix the tool
3. Verify the fix works
4. Update the workflow with the new approach
5. Move on with a more robust system

This loop is how the framework improves over time.

## File Structure

**What goes where:**
- **Deliverables**: Final outputs go to cloud services (Google Sheets, Slides, etc.) where I can access them directly
- **Intermediates**: Temporary processing files that can be regenerated

**Directory layout:**
```
.tmp/           # Temporary files (scraped data, intermediate exports). Regenerated as needed.
tools/          # Python scripts for deterministic execution
workflows/      # Markdown SOPs defining what to do and how
.env            # API keys and environment variables (NEVER store secrets anywhere else)
credentials.json, token.json  # Google OAuth (gitignored)
```

**Core principle:** Local files are just for processing. Anything I need to see or use lives in cloud services. Everything in `.tmp/` is disposable.

## Bottom Line

You sit between what I want (workflows) and what actually gets done (tools). Your job is to read instructions, make smart decisions, call the right tools, recover from errors, and keep improving the system as you go.

Stay pragmatic. Stay reliable. Keep learning.

## Project Context

**Single source of truth:** `docs/keelgtm_context.md`

Read this file at the start of every session. It contains: what keelGTM is, both offerings, pricing, funnel logic, target buyer, team, brand guidelines, copywriting rules, Hormozi positioning framework, what has been built, and what needs to be built next.

Do not re-read `hormozi_leads.md` or `prospect_validation_tool.html` for general context. The context file covers what matters from both. Only read those originals if you need technical depth on a specific detail.

---

## Brand Guidelines

### Colors

- Background: `#291001` (dark mahogany)
- Text: `#e1dfdb` (cream)
- Accent: `#ff5930` (orange)
- Border: `rgba(225,223,219,0.08)`

### Typography

- Headlines: Playfair Display, serif
- Body: Inter, sans-serif

### Design language

- Wave grid animation on all pages
- Grain texture overlay on all pages
- GSAP scroll animations
- Scroll progress bar
- Dark, editorial, premium feel

### Logo

- Located at `assets/logos/1.svg`
- Use only this logo, no substitutes

## Copywriting Rules

These rules apply to every single piece of copy written anywhere in this project, in any file, at any time, no exceptions.

- **No em dashes.** Never use — anywhere. Not in headlines, not in body copy, not in labels, not in comments. Use a comma, a period, or rewrite the sentence instead.
- **No filler words.** Never use: seamless, leverage, streamline, cutting-edge, innovative, robust, powerful, game-changing, best-in-class, world-class, unlock, elevate.
- **No corporate speak.** Write the way a sharp, direct person talks. Short sentences. Plain English. Say what it is.
- **No unnecessary punctuation.** No exclamation marks in copy. No ellipses for dramatic effect.
- **Active voice always.** Never passive voice.
- **Specificity over vagueness.** "250 prospects validated in one run" not "fast results." "ICP-matched account list" not "targeted leads."
- **Headlines are statements, not questions.** Never write a headline as a question.
- **One idea per sentence.** If a sentence has two ideas, split it into two sentences.

## Build quality rules (All Code Is Slop)

Sources: Lauren Tan, "All Code Is Slop (Except Mine)", and the "5 new rules" video on the same talk. Project rules win where they conflict.

**Trust order: push every check as high up this list as it will go.**
1. Codebase: change the API, structure or folder layout so the mistake can't be written.
2. Static checks: types, lint rules, tests, CI. Deterministic, run every time.
3. Verification: use the real thing and capture proof.
4. Prose: rules and skills, only for calls that still need judgment.
5. Human review: last resort.

**Rule 1. Done means proven.**
- Before building, state what proof of "done" looks like (a screenshot of the working page, every link clicked, every number matched back to its source sheet). "Tests pass" alone is not proof.
- Run the gates (typecheck, lint, tests, build) and report the real output. Never call work done on a red gate. If it can't be verified, say so.

**Rule 2. Use it like a real person would.**
- Drive the actual feature, open the actual deck/PDF/sheet, run one real example of an automation end to end, and show what came out.

**Rule 3. The builder doesn't grade its own work.**
- Agents rate their own work too kindly. For anything non-trivial, finish with `/verify-handoff` so a fresh session runs `/verify`, or use `/code-review`.
- Green CI is not proof on its own: check that tests assert the asked behaviour, not just echo the code.

**Rule 4. One-way doors get a human look or a hard block.**
- Sending (email, Slack, Apollo), deleting, paying, publishing, deploying and writing to live/prod data can't be undone. Never do them without the user's explicit go for that exact action.
- Two-way doors (code on a branch, drafts, local files) can be left to the checks.

**Rule 5. Every correction becomes a check.**
- When the user corrects you, fix the instance, then propose the lint rule, type, test or API change that stops it recurring, and add it to that repo.
- Write a prose rule only when no check can catch it.

**Code is memory: don't plant bad patterns.**
- No workarounds that hide a design problem (`setTimeout(…, 0)`, blanket try/catch, `as any`, `eslint-disable`, blind retries). Fix the cause or flag it.
- No comments that justify a workaround; the next agent copies whatever the code shows.
- Copy good patterns only. When a bad pattern is spreading, flag it for cleanup.
- Comments only where intent isn't obvious from the code.
- No unsolicited Markdown files unless asked or the project's rules require them.

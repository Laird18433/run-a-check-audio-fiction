---
name: run-a-check
description: Review one episode or chapter of {{SERIES_NAME}} whenever {{AUTHOR}} asks for a check or review of an episode or draft, in any wording ("run a check", "check episode 12", "review this draft"). Five reviewers return one ranked list of proposed excerpts. Never redrafts.
---

# Run a check

<!--
SETUP NOTE (delete this block once the placeholders are filled in).
This skill was shared from someone else's project. Before using it, replace every
{{PLACEHOLDER}} with your own value. The README that came with it lists each one.
If you don't keep a document this skill names, either create it (the README says
what goes in it) or delete the line that mentions it.
-->

This skill's files: this procedure, `references/examples.md` (your approved examples), `references/tts-rules.md` (your narration rules), `references/colloquialisms.md` (verified usage) and `scripts/check_tts.py` (an automatic first pass). They live at `{{SKILL_FOLDER}}`. Read the latest version of each before every run.

{{AUTHOR}} asks for a check on an episode: a draft in progress, a draft awaiting review, or a finished episode named by number and title. The result is one ranked list of findings, each with the current text, a suggested minimal change and the reason. **Never redraft.** {{AUTHOR}} decides what changes; approved revisions go into the episode's existing draft.

**File naming and placement (defaults).** Every episode file is named `{{FILE_NAME_FORMAT}}`, with the number and title exactly as the episode map gives them. These are defaults: when {{AUTHOR}} names a different file name, location or source for a job, follow that direction for the job and record it.

## 1. Pin the revision and the sources

- **Scope.** An episode check means all five lenses unless {{AUTHOR}} explicitly asks for a narrower review. A symptom mentioned as the reason for asking is context, not a scope restriction. Record any explicit limit and label the report “Narrowed: …”. Do not add production, video, art, or other side work.
- `{{SOURCE_OF_TRUTH}}` is the only source of canon. Use its latest version and record which version that is (for a git repository, the commit).
- Identify the exact text under review: the file and its version (for a file supplied from somewhere else, where it came from and when it was read). If it can't be read or identified, stop and say so. Never fill a gap with something that sounds right.
- **Which version of an episode to read.** For every episode this check reads (the episode under review, its neighbours, callbacks), use its latest approved draft that hasn't been published yet if one exists, and the published version in `{{SOURCE_OF_TRUTH}}` only when none does, so approved changes are never bypassed. For the episode under review, a draft currently in review comes first. Say which version you used for each. Approved revisions go into that same draft (or a new one started from the published version, named as above, if none exists); don't start a separate draft of the same episode alongside it unless {{AUTHOR}} asks. Publication status still comes from the episode map. Pin each selected source by path and revision. Prefer a specifically authorized review source if one is named; do not pick an unrelated open PR. If a higher-priority current draft exists but cannot be read, or equally authoritative candidates conflict, report that exact blocker and stop the affected check. Fall back only after confirming the higher-priority source is absent, not when access is missing or uncertain.
- Episode numbers and titles come from the episode map (`{{EPISODE_MAP}}`). An episode already in the map must match its number and title there exactly. A new episode follows the map's format. Never take a number or title from a file name.
- Read: the episode; the episode before it and, if it exists, the one after (for the seams between them); the episode brief, if there is one; the season or arc outline that governs it; the series bible pages that bear on it (at minimum: principal characters, supporting characters, the magic or world rules, approved names, geography); the platform's content rules (`{{PLATFORM_RULES}}`); `references/examples.md`; `references/tts-rules.md`; `references/colloquialisms.md`.
- **Settled creative intent (required before any review).** Write down the episode's approved purpose and its protected creative decisions, each with its source. Settled intent comes only from: the settled-decisions section of `{{PROJECT_INSTRUCTIONS}}`; {{AUTHOR}}'s rulings recorded in `references/examples.md`; the purpose stated in the episode brief and the governing outline; and decisions {{AUTHOR}} recorded for this episode. Nothing else counts as settled, and nothing is settled by inference. Judge whether the episode fulfils that purpose, not whether it follows generic conventions; a deliberate departure from a convention is not a defect. Never re-flag a settled decision. Raise one only with new, concrete evidence of a continuity, comprehension, compliance or listener problem, labelled as evidence and kept apart from preference; only {{AUTHOR}} reopens it.
- Check publication status in the episode map. In a published episode, every finding is **for awareness only**, and that is its only category, because every fix after release costs an edit.{{LOCKED_EPISODES_RULE}}
- Count the words with code, never by estimate. The length standard is {{WORD_RANGE}}. Flag any draft over the ceiling, unless the episode's brief sets a different limit.

## 2. Run the scripted checks

`python3 scripts/check_tts.py <episode file>` (works on .docx, .md or .txt). Give the output to the TTS reviewer. The script is a net, not a verdict: every hit is confirmed in context before it becomes a finding.

## 3. Five reviewers

Five reviewers, five separate full reads. Never fold the lenses into one read: one lens's findings (usually the script's TTS hits) crowd out the others, and a skimmed lens looks the same as a clean one.

- **Where the assistant can start subagents, start five in parallel, one per lens.** Give each one: its lens description below, word for word; the exact episode file and version; the neighbouring episodes; the examples sections and bible pages its lens depends on; the colloquialism reference and the evidence and colloquialism checks below; the script output (TTS and cinematic lenses); {{AUTHOR}}'s rulings that apply; the settled purpose and protected decisions from step 1; and the finding format. Each reads the whole episode for its lens only and returns its findings plus a coverage note.
- **Where subagents aren't available** (for example in an ordinary chat), run the five lenses one after another, each as its own full read of the episode, and write each lens's findings and coverage note before starting the next.
- **Coverage note (required from every lens):** which examples sections and rules it checked, how many passages it looked at closely, and its findings, or "no findings" with the passages it checked. A lens that returns no coverage note has not run; run it again.

**Evidence bar (all five lenses).** Read the passage in context and test the strongest plausible natural reading before keeping a concern. Name the concrete consequence for the listener or story. If the concern does not survive, record it as screened out, not as a finding. [Examples section 12](references/examples.md#12-not-a-defect-in-this-context) gives scoped illustrations and positive controls. A verified violation of an explicit project or narration rule remains a finding (low-severity house style when appropriate), even if it does not create audible ambiguity. A lint flag alone does not establish that the rule applies.

**Colloquialism check (all five lenses).** For a concern that depends on reading informal or figurative language literally, check the exchange and [shared reference](references/colloquialisms.md) first. If the natural meaning fits, record the phrase, sense, evidence or lookup limitation, and dismissal reason in the coverage note for consolidation. On a relevant miss, verify the sense with a reliable dictionary or documented usage. Queue verified additions with source and scope for the coordinator to deduplicate through the project’s skill-maintenance workflow, not from inside a manuscript review. If lookup is unavailable or inconclusive, drop objections that need an unsupported literal reading. Keep independently supported comprehension, continuity, or TTS problems; unfamiliarity alone is not evidence of an error.

Each finding records: the shortest locating quote, the problem as a listener would experience it, the smallest effective change, the source that supports it, and whether it is required or optional.

1. **TTS narration** (`references/tts-rules.md`). Speaker identification, quote marks, punctuation, numbers, mispronunciation risks, lines TTS may swallow, anything a single neutral voice would make ambiguous. Label findings as text-based predictions, distinct from evidence from an actual audio render. Never claim to have heard audio. Never propose a test render. A new pattern of fix is piloted on one episode’s text first, checking that the spoken words and approved beats survive, before it is recommended more widely.
2. **Cinematic prose** (examples sections 2, 3 and 10). Read the whole episode for this alone. Find the moment each scene exists for and check that it is shown step by step, not summarized in a line ("By the time they reached the gate…"). Flag clipped narration: chains of short sentences ("Someone knocked. She opened the door."), fragments, one-line paragraphs that only set up the next speaker tag, and runs of short exchanges with flat tags; suggest full sentences that connect. Short beats that carry meaning stay (section 10). Check spatial clarity and continuity of movement.{{SERIES_SPECIFIC_CINEMATIC_RULES}}
3. **Emotional depth and character truth.** Reactions are earned; each character acts from their own point of view and history; social behaviour is natural; nothing is overstated. Flag emotional-sounding prose standing in for depth: trite tropes and stock romantic exchanges (examples section 7). Never flatten an emotional climax: a familiar phrase that carries the release the scene has built stays. Preserve each character's enduring traits, including neurodivergence, orientation, consent and boundaries.
4. **Story purpose.** Every beat advances the story or the listener's experience. Flag procedural, box-checking beats, scenes that rush to their objective, repetition across episode seams, explanation after a moment has landed, and an ending that doesn't land or create forward interest (no contrived cliffhangers).
5. **Canon, continuity and platform rules.** Check against the series bible and preceding episodes: invented details, terminology, setting, named characters who have no character entry in the bible, and the series' own fixed rules{{SERIES_CANON_RULES}}. Flag **claims that outrun the story** (power, speed, healing, scale, numbers, time spans) and figures that are round, repeated or unchecked against the timeline (examples section 11). Silence in an earlier episode is not a contradiction: don't flag a plausible addition as a callback error. Check the platform's content rules.



**Colloquialism index maintenance.** A verified unfamiliar sense is a maintenance deliverable, not just a note. The coordinator deduplicates by normalized expression and attested sense, records variants, reliable source and context limits, and persists the batch on the maintenance PR with an owner and check-by. Route entries from a real finding or author ruling to both editions, using neutral examples in the public copy. Once authorized and reviewed, reopen both index files and verify each intended row exists exactly once and a second pass recognizes it; otherwise record the specific blocker. Use the scratch index only for synthetic trials. Do not add guesses, maintain the index from a single lens, or edit the manuscript as part of index maintenance.

**Honorifics and forms of address (canon lens).** First verify the title and relationship at that story point against the exact utterance, setting, character record, and previously established forms. Distinguish formal rank from courtesy or intentional characterization; office, marriage, gender and familiarity are not standalone proof. If canon is silent and a real historical or protocol analogy matters, look up the applicable period and jurisdiction in a reliable source. Give the supported scope and a fitting alternative only where needed. Custom canon takes precedence. If the sources are inconclusive, name the uncertainty rather than correcting by analogy.

**Story-defined abilities (canon lens).** Compare the action with the established mechanism, limits and state, not with ordinary real-world capability alone. An unsupported leap or contradiction with an actual story limit is still eligible. Don't use genre as a blanket excuse or infer a rule from silence.

## 4. Consolidate

- Read every finding against the whole story, not the sentence alone. Drop anything that only makes sense in isolation, and anything that contradicts an approved passage, one of {{AUTHOR}}'s rulings in the examples, or a settled decision from step 1.
- Verify the screened candidates from each lens and apply the evidence bar to the remaining findings. List candidates dismissed before presentation only under “Considered and dismissed” in the report. Keep already-presented findings until {{AUTHOR}} rules; if a new reading changes the recommendation, explain it rather than withdrawing the finding. Preserve prior rulings.
- Merge duplicates across reviewers; keep the strongest reason.
- Check every proposed fix in its whole paragraph for first-hearing clarity, tense, point of view, established behavior, and continuity. Re-run scripted checks. Add no unsupported facts; explicitly identify effects on already approved text. Give a before/after at the exact approved passage and explicitly flag any changed wording; a recommendation never authorizes silently implementing it. Where dialogue must stay unchanged, verify the spoken words independently and name any narration changes. Repair or withdraw a fix that creates a new problem before presenting it. Keep a supported finding even if no small, safe fix exists.
- Verify every episode reference against the episode map.
- Confirm the list covers the review checklist in `{{PROJECT_INSTRUCTIONS}}`, including platform compliance.
- Resolve source-answerable questions in the report and give the basis. Reserve questions for material gaps or conflicts, genuine creative choices, and approvals only {{AUTHOR}} can make. Do not turn silence into a contradiction or permission. If a material question cannot be resolved, quote the conflicting passages with exact locators (or say which authority is absent), state what is unknown, and ask the exact question; don't substitute a related answer.
- Rank: listener confusion and canon errors first, then missed key moments and emotional truth, then pacing and purpose, then polish.

## 5. Output

Save the full report with the exact episode revision in the project's review record. If the project uses GitHub, post it as a comment on the PR for that episode revision, or use a dedicated review PR with a review artifact if needed. Do not edit a manuscript to create a review record. Without PRs, use the configured workflow's versioned review note or thread. Do not post episode reports in the skill-maintenance discussion. Return, in this order:

1. **Header:** episode number and title, the version checked (file and version), the version of the source of truth, publication status, word count, sources read.
2. **Coverage:** one line per lens from its coverage note (what it checked, how many findings, and the screened count), so {{AUTHOR}} can see at a glance that all five ran.
3. **Ranked findings.** For each: number, lens, required or optional, the current text (shortest locating excerpt), the suggested text, why, and the source.
4. **Awareness only:** for a published episode, every finding goes here and nowhere else, without the required/optional label.
5. **Canon questions for {{AUTHOR}}.**
6. **Considered and dismissed:** every candidate screened out before presentation, with a short locator and reason. These are not findings or decisions and are not brought up in the interactive walkthrough. Anything already presented as a finding stays until {{AUTHOR}} rules.
7. **What works:** two or three passages to keep, so revisions don't erase them.

**Interactive walkthrough.** If {{AUTHOR}} reviews interactively, present one unresolved finding at a time in rank order, with enough surrounding text and a recommendation. Apply earlier rulings and do not ask for the same approval twice. When {{AUTHOR}} offers a passage back as their chosen wording, record the approval for that exact text and scope, not any unrelated edit or merge.

Then stop and wait. No redraft until {{AUTHOR}} authorizes it, and then only the changes {{AUTHOR}} approved.{{HANDOFF_STEP}}

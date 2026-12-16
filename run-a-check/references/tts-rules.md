# TTS rules: one narrator voice

These are the narration rules from the original project, with its story details removed. They assume every character is read by the same text-to-speech (TTS) voice. Keep the ones that fit your narration tool, change the rest, and add any problem you actually hear in a render.

## Ground rules

- If your narration tool only renders audio at publication, problems can't be previewed and every fix after release costs an edit. Catch problems on the page. A new pattern of fix is tried on one episode's text first, checking that the spoken words and approved beats survive, before it is recommended widely.
- Every TTS finding from reading the text is a prediction. Say so, and keep it distinct from anything heard in an actual render. Never claim to have heard audio.
- The test for every line: would a listener hearing it once, in one neutral voice, know who is speaking, what they are doing and what has changed?

## Who is speaking

1. Every change of speaker is identified, preferably before or at the start of the line. Never rely on alternation, paragraph breaks or quote marks.
   - No reply without a clear identifying cue (a speech tag or the speaker's own action), even in a two-person exchange. An action that clearly identifies the speaker is enough; no speech tag is needed.
   - The identifying tag or action is in the same paragraph as the line.
2. No tag after a quote. A trailing tag ("…we leave tonight," she said) can be heard as part of the dialogue.
3. Nothing goes between a tag and its quote. The action goes in its own sentence first ("Ellen set down the cup. “I've tried…”"). A single adverb or an addressee is fine.
4. Best identifier: the speaker's own action. Next best: plain "said" or "asked." A delivery verb (whispered, shouted) only when it tells the listener how the line sounds. Don't add a tag when the action already identifies the speaker.
5. One speaker per paragraph.
6. Interruptions. The original project heard an acted-out cut-off ("…we'll need more by—") rendered with no pause, the last word stranded, and nothing that sounded like an interruption. The fix being tried: the interrupted line ends on a complete sentence, and the narration says what was cut off and who interrupted, before the interrupter's words, in the same paragraph ("He had barely begun to explain the cost when Ellen cut him off. “We can't afford it.”"). Never put the interruption tag after the words or in a paragraph of its own. An ellipsis is still fine for a speaker trailing off on their own. When narration interrupts a long speech, re-identify who resumes.
7. No more than three fronted tags in a row, and never three "[Name] said," in a row. Vary with action.

Stiff tag verbs (declared, confirmed, announced, instructed, explained, added) and reaction-only paragraphs that exist only to set up a tag are style problems; see `examples.md` section 4.

## Clarity on first hearing

8. Pronouns have one clear antecedent. Positions and movement are clear. Every shift in time, place or point of view is signposted.
9. Short narration lines that TTS may swallow (one-word paragraphs, clipped fragments) are flagged unless the pause carries meaning (`examples.md` section 10).
10. Italics are invisible in audio. A thought, emphasis or sound cue carried only by italics must be framed in words ("she thought").
11. No nested quotes inside dialogue; use reported speech.
12. Similar-sounding names sharing a scene are flagged; lean on full names or roles there. List your own risky pairs here: {{SOUND_ALIKE_NAMES}}.
13. Words likely to be mispronounced are flagged: names, invented terms, heteronyms (read, lead, wound, tear) and unusual words. Suggest a respelling or a substitute.
14. Choice questions. The original project heard "Am I to inherit X or Y?" rendered as two separate questions, rising on X. The fix being tried: let the first words announce the choice ("Which am I to inherit, X or Y?"), or repeat the verb after "or". A real yes/no question ("Do you have tea or coffee?" meaning "anything to drink?") needs nothing, so every hit is checked in context.

## Punctuation and numbers

15. Ellipses only inside dialogue, for hesitation, and sparingly.
16. Numbers and currency written as words.
17. No em dashes. Use a comma, a full stop or a new sentence.
18. No parentheses or brackets in narration; TTS reads straight through them.
19. Curly quotes, balanced.

## Scripted checks

`scripts/check_tts.py EPISODE` flags: tag after quote; interruption announced after the words or in its own paragraph; acted-out cut-off followed by an interruption; choice question shaped as yes/no; line not identified before the quote; possible second speaker in a paragraph; words between tag and quote; stiff tag verbs; more than three fronted tags in a row; three "[Name] said," in a row; straight or unbalanced quotes; nested quotes; em dashes; digits; ellipses outside dialogue; parentheses; italics; very short narration paragraphs; clipped narration; word count.

The script is a net, not a verdict: every hit is a prompt for review, never an automatic edit. Verify each hit against the surrounding lines, especially interruptions, cut-offs and questions that offer alternatives. Many short paragraphs are deliberate.

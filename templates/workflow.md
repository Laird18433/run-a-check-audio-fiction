# Workflow

Who does what, and how a draft moves from idea to published episode. Two versions; keep the one you use.

## Claude only
1. **Plan.** In one conversation (or a Claude Project), agree the episode's purpose and beats with Claude, and save them as an episode brief.
2. **Draft.** In a separate conversation, Claude drafts from the brief and the source documents. Name each episode's file one way, [for example Episode 03 - Title], and add a label for each version (for example "draft 2"). Start from the latest approved draft if there is one, otherwise the published episode. Never overwrite an approved version.
3. **Check.** Ask Claude to "run a check". Read the findings and approve or reject each one.
4. **Revise.** Claude applies only the changes you approved and gives you the full revised text.
5. **Approve.** The author's approval of the draft is its own step. Record the draft revision that was approved and the canon baseline it was written against, separately.
6. **Update canon.** After approval, prepare one clean canon update: the accepted manuscript and only the Bible changes the author approved (use the canon-change template). A draft is never canon until this step.
7. **Publish.** Publishing is a separate step from approval and from the canon update. Change the episode's status in the episode map to published only once publication is confirmed.

## The original setup (ChatGPT and Claude, with GitHub)
1. ChatGPT and the author agree the episode's objectives; ChatGPT writes the episode brief and keeps the series bible.
2. Claude drafts on its own branch in a GitHub repository, in a file named `Episode NN - Title.md`, revising the episode's existing unpublished draft if there is one, and opens a pull request titled "Ready for review: Episode [number]".
3. ChatGPT reviews that exact version. Claude applies the approved revisions in the same pull request, so there is only ever one draft.
4. Every pull request records the draft revision and the canon baseline separately.
5. After the author approves, ChatGPT prepares a clean canon update with the accepted manuscript and only the approved Bible changes. That update is separate from the draft pull request; the draft is never merged into canon. The author decides every merge.
6. Pocket FM's narration tool gives an independent final review before publication. Publication is tracked as its own step, and the episode map shows an episode as published only once publication is confirmed.
7. At the end of each step Claude writes a paste-ready message for ChatGPT, so the author can pass it along without retyping.

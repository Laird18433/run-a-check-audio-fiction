# Start here: Onboard a creative project

**Temporary onboarding preview.** You don't need a ZIP or an installed skill to try this.

In a new chat, give your assistant the link to this README and ask it to help set up your writing project. It should read this file, start with your working title, and ask one question at a time. If it can't open links, save this README and attach it instead.

# AI setup instructions for Onboard a creative project

Whether you retrieved this README by link or received it as an attachment, when the user asks you to follow it, follow SKILL as the onboarding instructions and REFERENCE as the required Project Setup record and verification matrix. GUIDE is background for the writer. The link `references/project-setup.md` in SKILL points to the REFERENCE section below; the reference is already present. Tell the user whether you loaded the skill or are following this README. If your tools cannot do a required step, explain the exact blocker; do not claim readiness. Ask one question at a time, and skip what the user already supplied. An attachment is not approval to write, publish, install, or spend.

The installable skill and required reference are embedded unchanged. Source SHA-256:
- SKILL: `648ab1bdccce31b2d0ac5308de4b803308c234cd661bd399de6ffa95dd801778`
- REFERENCE: `efd1e2350fd0d86bd2b2eac0a7c1461b10bffb0420b6b0d9ff00447b625b2ec4`

<!-- BEGIN SKILL -->
---
name: onboard-creative-project
description: Set up and verify a fiction project workspace for independent or contest-driven planning, manuscript review, or audio/video production. Use when establishing a new project or extending its verified workflow. Does not draft the story, enter a contest, publish, or install other skills.
---

# Onboard a creative project

The deliverable is a durable [Project Setup record](references/project-setup.md) and a verified handoff for the specific workflow the owner selected. A plan alone does not onboard the project. Use the project’s authorized tools and repository; the skill does not grant access or authorize a payment, public disclosure, merge, or contest entry.

## Intake and scope

- **Independent:** capture a working title, a short premise, intended format and audience if known, and the first planning deliverable. Mark provisional ideas as such.
- **Contest-driven:** capture the same creative brief plus the actual contest and dated official materials. Record which source establishes each constraint, eligibility rule, deadline with time zone, threshold, and entry route. Separate contest qualification from benefits or later contracting. If official sources conflict, hold only contest-dependent setup; continue independent workspace steps. Do not make an owner preference settle an official source conflict.
- Separately offer concise setup or a walkthrough. Both produce the same result and run the same checks. Switch guidance depth without changing scope or readiness. Keep owner sign-in, account creation, credentials and billing with the owner.

## Establish and verify

1. Confirm the intended workspace, audience, chosen record route and allowed writes; use existing authorized assets where possible. For GitHub, confirm the repo and branch. Confirm which standards and episode-proof files, branches and draft PRs the owner has authorized before writing. Put the record at `project-setup.md` or another explicitly recorded stable path. Scaffold real tracked paths (planning, proposed manuscripts, and canon stubs; production assets only as needed) on an authorized branch or in the authorized non-GitHub workspace. Follow [standards and production records](references/project-setup.md#set-up-standards-and-production-records) to create and verify this foundation, then pin it in Project Setup. Do not initialize canon with guesses or merge a sandbox fixture.
2. Run the required checks from the reference matrix. Read the expected repo/base or workspace/version, make a harmless authorized write in the designated location, reopen the exact result, verify layout and visibility, and scan the record and review for accidentally included secrets without quoting them. Verify the actual downstream role’s access and destination, not just your own. Do not post or share proof material before checking it for secrets.
3. If the workflow uses PR review, open or reuse an authorized labeled draft proof PR for the harmless write, verify its source and target, and re-read the baseline to confirm main did not change. Require fresh evidence at the pinned base, even on a reused proof PR. Before posting a timed challenge, confirm each required participant's delivery route reaches this exact PR. A known watcher for another PR does not count. If no route is confirmed, use the authorized kickoff channel or give the owner a copyable repo slug and PR URL; hold only that handoff until the route is confirmed. Name participants plainly; never guess a GitHub @handle from an agent name. Record how and when the kickoff was delivered and give the participant a realistic reply window for that route. If the clock expires, distinguish no confirmed delivery route from no receipt after confirmed kickoff; do not infer access denial from silence. Each required participant proves its own access: read the named revision; make and reopen a harmless write only if its role needs write access; and, if its role relies on event receipt, acknowledge the current proof comment by ID and name the revision read. Save each receipt ID and check-by time. A missing receipt at that time blocks only the workflow that needs it; name the missing participant and check. A receipt proves this handoff, not blanket access or future watcher coverage. For an alternate review route, verify the equivalent real handoff. Keep labeled non-production proof artifacts by default; no silent destructive cleanup.
4. For audio/video, verify the selected authorized provider. If no authorization covers a metered sample, pause only that check for approval. Save one short sample at the durable media destination; record its ID and hash. Have a receiving session reopen and fully decode it, verify expected duration and signal, and have a capable listener actually play it. Name the listener and method. Text recognition and a non-silent decoded waveform do not count as listening. If only the owner can listen, say so and leave the required check open until verified. No media job is needed for a planning-only test.
5. Record passed, blocked and not applicable checks with evidence and reasons. Use **In progress** for incomplete work, **Blocked** for a required failed/unavailable check, and **Ready for [specific workflow]** only when all its required checks have passed. Save and reopen the complete packet. Recheck the saved packet, proof record and outgoing handoff for secrets before sharing the pinned revision and source pointers with the named downstream owner. Report only the user's real decisions; tell them promptly when their action could clear a blocker. Continue unblocked work separately.

The receiving workflow checks the verified scope and the pinned, owner-approved standards revision before relying on this record. If a PR head or workspace document differs from its pin, do not use the newer settings without approval. Revalidate missing or invalidated checks when adding manuscript review or media, changing the repository, branch, participants, credentials or provider. A planning pass never silently becomes manuscript, contest, or video readiness.
<!-- END SKILL -->

<!-- BEGIN REFERENCE -->
# Project Setup record and verification matrix

Save one record at `project-setup.md` unless an authorized alternative is identified and recorded for downstream workflows. Populate all six fields. Do not store credentials or raw signed URLs.

1. **Identity and intent:** title, independent/contest path, brief, audience/format if known, selected workflow, first planning deliverable.
2. **Authoritative sources:** links/paths, revisions/dates, governing conditions, uncertainty and source conflicts; separate contest eligibility/entry from workspace readiness.
3. **Workspace:** repository and visibility, default/working branch and base revision when using GitHub; otherwise record the authorized workspace, access and version; stable tracked planning, proposed, canon and relevant asset paths.
4. **Workflow and boundaries:** approval and review destinations, role assignments and powers, downstream owner, actions expressly outside scope; record the standards path/revision, Standards PR if used, and episode logging and receipt routes.
5. **Tooling:** approved provider and non-secret account reference, credential owner, payment authorization when applicable, and case-by-case applicability.
6. **Verification and handoff:** checked scope and commit, named check operator/role, time, exact evidence (including retrieved file, successful operation or failure), result and next owner. Record saved packet version and receiving workflow. Use In progress, Blocked, or Ready for an exact named workflow. Record explicit not-applicable reasons; no claim of pass from missing evidence.

| Verify | Planning only | Manuscript/review | Audio/video |
| --- | --- | --- | --- |
| Correct authorized workspace/version & visibility; harmless authorized write and exact readback; no secrets | Required | Required | Required |
| Layout | Planning + mapped proposed/canon stubs | Proposed and canon paths with access for exact roles | Pinned source, production media and review destinations |
| Review route and actual collaborators | Required if in scope; no unused second agent | Draft PR/readback + unchanged baseline for GitHub, otherwise prove authorized alternate; prove event receipt where relied on | Same; verify actual editor and review route |
| Standards and episode records | Create or reuse standards; verify records route and pin locators | Same; verify relevant roles | Same; verify the approved settings for the intended workflow |
| Official source version, applicability, thresholds, deadlines and entry conflicts | Required if contest-dependent | Required if contest-dependent | Required if contest-dependent |
| Durable short sample, different-session reopen/decode, actual playback | Not applicable | Required only if media is in scope | Required |

Reject these shortcuts: read-only access claimed as a write pass; source conflict called an eligibility pass; a notice called actual review delivery; a preview or ASR result called listening; narrow readiness copied into a broader workflow; a skeleton setup file called a complete packet. Record a failed write on a controlled non-production fixture, not by altering real repository protections.

## Set up standards and production records

Set up and verify the records before the first handoff, for public and private projects alike. Use the owner’s confirmed route; missing GitHub access does not choose the fallback. Record approval for each type of write in scope: the standards file, any Standards branch and draft PR, and the separate proof log and proof PR if used. A harmless file-write permission does not imply permission to open a PR.

1. **Find the existing reference first.** Check the project profile, README, topic index, authorized workspace and relevant PRs; the existing file may have any name. Reuse it under its actual name. If no reference can be found, confirm with the owner before creating the starter. Record what was checked and what was approved.
2. **GitHub:** If standards and a Standards PR already exist, reopen both and pin the owner-approved commit, not just the latest PR head. If the standards file exists on the default branch but no PR exists, pin its commit and write “Standards PR: none yet; open on the first real change.” No dummy diff or PR. If there is no standards file and creation is approved, create a starter `production-standards.md` on the authorized branch and open a dedicated draft PR titled **Standards**. Record the file, commit and PR URL, if any. Keep attempts on the separate episode work PR: choose PR comments or a tracked log on that PR’s branch explicitly, and record the precise write and read location in Project Setup. Check that route with an approved, labeled non-production proof record. The project-level setup record belongs at its own durable project-level locator, not only on an episode branch. Do not merge as part of setup.
3. **Without GitHub:** Create or reuse the standards document and a per-episode log template in the authorized durable workspace. Record a stable locator and SHA-256 for the standards; also capture the platform version ID or modified time if available. Verify that the named downstream session can reopen the exact bytes and compare the hash; separately write and reopen a harmless log entry on the actual route. Use an explicit manual handoff receipt when required, with no repository, branch, PR or watcher needed.
4. **Approve values, not files.** Seed sections for export preset, quality checks, spend ceiling and stop conditions, and the episode-record route. Label suggested or unset settings as pending. For each approved production setting, cite the owner’s exact approval (stable link or dated quotation in the setup record). An approved file or open PR alone does not establish approval of a seeded setting. Pending media-only choices can coexist with Ready for planning but cannot authorize audio/video production. Log every paid or unpaid attempt, including failures, rejects, retries and test exports, with settings, outcome, evidence and cost when known.
5. **Use the pin.** On handoff, verify the approved standards revision and record route. When reopening the setup, compare the recorded GitHub pin with the Standards PR head (or the default-branch file when there is no PR), or compare the current document hash on the alternate route. A newer revision is not automatically approved. Keep the last approved pin if it remains available and applicable; surface drift and obtain owner approval before using the newer revision. Block dependent work if the approved revision cannot be recovered or no longer meets the new request. Record the checked evidence and exact blocker; continue unrelated work.
<!-- END REFERENCE -->

<!-- BEGIN GUIDE -->
# Choose a home for your writing project

## Before you start

Use the Start Here page for the full startup prompt and attachment instructions. This is the manual guide. If you’ve already started with an assistant, use the short follow-up prompts below at the relevant step.

## Why choose GitHub?

GitHub is an established online platform used by millions of developers and teams around the world to track changes, review proposed work, and control access to projects. You can use those same tools for manuscripts, character notes, and planning documents without writing code. Each project lives in a workspace called a **repository**, or **repo**. [About GitHub](https://github.com/platform)

Say your assistant suggests rewriting your opening. In GitHub, it can put the rewrite up for review without replacing your accepted draft. That review page is called a **pull request**, or **PR**. You can see what changed, discuss specific edits, and decide whether to accept them. Later, if you want to know why a scene moved or recover the previous wording, the earlier versions and review history are still there.

GitHub is especially useful if you write on more than one device, work with a co-author or multiple assistants, or want an easy way to tell the current manuscript from proposed changes. For your writing project, choose a **private** repository and keep it private after publication. It holds your original manuscript, working notes, and drafts, not the copy you intend readers to see. Publish the finished book through your chosen publishing channel; there is no need to make its GitHub workspace public. A public repository is for material you deliberately want anyone to see, such as a tool you choose to share. In a private repo, you choose whom to invite and which tools to authorize, and you can protect your sign-in with [two-factor authentication](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github). Connecting one assistant doesn’t automatically give another assistant access. [How GitHub repository visibility works](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility)

**When a folder is enough:** If you’re writing on your own, prefer to keep files on your computer, or don’t want another account, choose a folder you control and back it up. Keep the approved draft, proposed edits, and dated decisions clearly separated. The onboarding skill can use that route too; you’ll manage versions and handoffs yourself rather than using GitHub’s review history. A folder on one device is only useful to an assistant that can actually access it.

<details>
<summary>Ask your assistant which option fits</summary>

```text
Help me decide between a private GitHub
repository and a backed-up folder for
this writing project. Ask me one question
at a time about how I work, then
recommend one route in plain language.
Don’t create anything yet.
Don’t publish or spend money.
```

</details>

**Ready to use GitHub?** Continue below. If you already have a repository for this project, skip to [Give onboarding the link](#give-onboarding-the-link). If you choose a folder instead, [skip the GitHub steps](#use-a-folder-instead). [GitHub Free](https://docs.github.com/en/get-started/learning-about-github/githubs-plans#github-free-for-personal-accounts) is an ongoing $0 plan, not a time-limited trial. You don’t have to upgrade or buy a subscription to keep a private writing repository.

## Decide whether you need a new repository

**Organize repositories around the story records your books share, not around the number of books you write.** Ask: Would these books use the same story bible for their worldbuilding, recurring characters, history, and continuity?

- **One shared story bible: use one repository.** For example, a first book and its sequel may share the same city, magic rules, and recurring characters. Keep those records together at the top of the repository and give each book its own folder as needed. You don’t need a separate repository just because you start book two.
- **Different story bibles: use separate repositories.** For example, a fantasy series with its own kingdoms, cast, and history gets a different repository from an unrelated series with a different world and characters. They don’t need to share a repository just because you wrote both. Separate access needs can also justify separate repositories.
- **An occasional crossover does not change this.** Keep the two worlds’ records where they are. Put the crossover in the project it belongs to and link to the relevant canon in both repositories. If it changes established facts in both worlds, record each change in the repository that owns those facts.

<details>
<summary>Ask your assistant whether to reuse a repo</summary>

```text
Help me decide whether this book belongs
in an existing repository or needs a new
one. Ask me one question at a time about
shared worldbuilding, recurring
characters, continuity, and who needs
access. Recommend the simplest setup.
Don’t move or create anything yet.
Don’t publish or spend money.
```

</details>

If you’re starting one book and don’t know whether it will become a series, create one private repository with a working title. Add book folders only when you need them.

## Create the repository

**Want the assistant to help with this step?** Copy this instead of following the manual instructions.

```text
Help me create a private repo and ask
one question at a time. If you can’t
create it, give me the manual step and
then take over. Don’t publish or spend
money.
```

<details>
<summary>Create a private repository yourself</summary>

1. **Sign in to GitHub.** If you need an account, [sign up](https://github.com/signup). Use your own account and complete any verification on GitHub. Do not share a password, code, or token with the assistant.
2. **[Open the new repository form](https://github.com/new?visibility=private).** This link opens the form in a browser where you’re signed in and asks GitHub to preselect **Private**. If you see a sign-in page, sign in first and then reopen the link. You’re in the right place when the page says **Create a new repository** and you see **Owner** and **Repository name**. If you land on another GitHub page, find the **+** menu in the top navigation bar near your profile picture, not the **+** in a comment editor. Choose **New repository**. [See GitHub’s screenshot of the top menu](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository#creating-a-new-repository-from-the-web-ui). Under **Owner**, choose your personal account unless you intentionally want an organization to own the project and you have permission to create it there.
3. **Enter a repository name.** A short working title with hyphens is enough, for example `river-house`. A description is optional. Do not include a private plot summary in the description.
4. **Choose Private** for your writing project, even if you plan to publish the finished book later. Leave **Add README**, **.gitignore**, and **license** unset. The repo can start empty; you do not need to write or add a README.
5. Scroll to the bottom of the form and select **Create repository**. On the page that opens, check the owner, name, and **Private** label. An empty repo may show **Quick setup** instead of a file list. That’s fine. If you already created an empty repo, use it; don’t create a second one.

</details>

## What onboarding sets up

Tell the assistant what you’re working on in your own words. For a new story, a short premise and the first thing you want to develop are enough. Onboarding should set up and verify the writing workspace first. If you already have an outline or a draft, tell it what you want to do with it. It should reuse what’s ready and set up only what that work needs.

<details>
<summary>What changes when I’m ready for review or production?</summary>

| If you want to… | Ask for… | What onboarding checks |
| --- | --- | --- |
| Start developing a story or outlining a book | **Planning** | You have a usable place to keep the brief, outline, worldbuilding, and later drafts. No media connection or paid test. |
| Get an existing manuscript reviewed | **Manuscript review** | The exact draft and canon are distinguishable, the reviewer can reach the right material, and there’s a place to record feedback and approvals. Onboarding sets this up; it does not review the manuscript itself. |
| Prepare to make audio or video | **Audio/video production setup** | The provider, media storage, and handoff work. If a paid sample is needed, the assistant asks before spending, then verifies that the sample can be reopened and played. Onboarding does not make an episode. |

You can add review or production later without making a new workspace. The assistant should ask when it needs access, approval for a paid test, or a decision about what you want ready, not ask you to choose a mode just to get started.

</details>

## Give onboarding the link

**Already have a repository?** Copy this. The assistant will ask for the link when it needs it.

```text
I already have a private repo. Ask for
its link, verify your access, and do the
setup I approve. Don’t publish or spend
money.
```

<details>
<summary>What to have ready and what to check afterward</summary>

1. Copy the repository page link from your browser, like `https://github.com/your-name/river-house`. It identifies a location; it doesn't grant anyone access.
2. Start a fresh chat using the Start Here instructions. If the skill is installed, the assistant can use it; otherwise give it the URL of this README or attach this file so it can follow the same checklist. Give the assistant the repo link when it asks. You don’t need to name an onboarding mode.
3. Let the skill verify it can open the exact repo before approving proposed changes. If it is empty, have the assistant initialize it and write the project README from your brief as part of the authorized setup. If the assistant cannot make the first commit, it should name the missing access or capability; you don’t need to draft the README yourself. If a README already exists, the assistant should read it before proposing changes. If it cannot see the repo, check that your assistant’s GitHub connection includes this repository. If you use multiple assistants, each needs its own appropriate access. Keep the repo private and don't paste credentials into chat.
4. At handoff, look for a link to **Project Setup** and a readiness statement for the scope you chose, or a specific blocker. The skill should tell you which paths, standards reference and review/logging route it verified. A planning handoff is not proof that media production is set up.

</details>

## Use a folder instead

If you don’t want to use GitHub, copy this. The assistant will ask which folder to use.

```text
I want to use a backed-up folder instead
of GitHub. Ask me where it is and verify
you can use it. Don’t publish or spend
money.
```

Choose a folder you can back up and that your assistant can access. Sharing its path alone doesn’t grant access.

<details>
<summary>Ask your assistant to verify the handoff</summary>

```text
Check whether this project workspace is
ready for my next writing task. Read the
saved Project Setup record and verify the
actual files and access that task depends
on. Tell me what passed and the one thing
I need to do if anything is blocked.
Don’t connect new services or spend
money.
Don’t publish or spend money.
```

</details>

## Can the assistant create it instead?

GitHub supports automated repository creation. An assistant can offer that route only when its connected account has a creation tool with the required permission. It should first confirm the owner, name, visibility, and whether to add a README, then verify what was created. An assistant that can edit files or open pull requests on existing repos cannot necessarily create a new repo. If the creation tool isn't available, use the browser steps above. Do not create a personal access token just to follow this guide.

[GitHub's repository creation guide](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository) · [GitHub's repository creation API](https://docs.github.com/en/rest/repos/repos#create-a-repository-for-the-authenticated-user)
<!-- END GUIDE -->


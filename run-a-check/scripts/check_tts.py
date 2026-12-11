#!/usr/bin/env python3
"""Scripted text-to-speech (TTS) checks for one episode or chapter of a serial.

Usage: python3 check_tts.py EPISODE.(docx|md|txt) [--json]

Prints one line per finding: paragraph number, check name, and the shortest
locating excerpt. Findings are text-based predictions for a single-voice
narrator; reviewers confirm each one in context before reporting it.
"""
import json
import re
import sys

TAG_VERBS = (
    "said|asked|replied|answered|whispered|shouted|called|cried|murmured|added|"
    "continued|declared|confirmed|announced|instructed|explained|exclaimed|"
    "interrupted|began|agreed|admitted|insisted|repeated|responded|remarked|"
    "observed|offered|suggested|warned|laughed|snapped|sighed|muttered|said softly"
)
STIFF_VERBS = "declared|confirmed|announced|instructed|explained|added"
INTERRUPT_VERBS = r"interrupted|intervened|interjected|broke in|cut in|cut (?:him|her|them) off"
PRONOUNS = "he|she|they|I|we|He|She|They|I|We"


def load(path):
    """Return a list of (text, italic_runs) paragraphs."""
    if path.lower().endswith(".docx"):
        import docx  # python-docx

        doc = docx.Document(path)
        paras = []
        for p in doc.paragraphs:
            if not p.text.strip():
                continue
            italics = [r.text for r in p.runs if r.italic and r.text.strip()]
            paras.append((p.text.strip(), italics))
        return paras
    with open(path, encoding="utf-8") as fh:
        raw = fh.read()
    blocks = [b.strip() for b in re.split(r"\n\s*\n", raw) if b.strip()]
    paras = []
    for b in blocks:
        if b.startswith("#"):
            continue
        italics = re.findall(r"(?<![*_])[*_]([^*_\n]+)[*_](?![*_])", b)
        paras.append((b, italics))
    return paras


def narration(text):
    """Text with quoted speech removed."""
    return re.sub(r"“[^”]*”?|\"[^\"]*\"?", " ", text)


def excerpt(text, start=0, length=70):
    s = text[max(0, start): start + length].replace("\n", " ")
    return s + ("…" if start + length < len(text) else "")


def check(paras):
    out = []

    def add(i, name, text, pos=0):
        out.append({"para": i + 1, "check": name, "excerpt": excerpt(text, pos)})

    fronted_run = 0
    said_run = 0
    words = 0
    for i, (text, italics) in enumerate(paras):
        if i == 0 and re.match(r"^Episode \d+\b", text):
            continue  # title line
        words += len(re.findall(r"[A-Za-z0-9’']+", text))
        has_quote = "“" in text or '"' in text

        # Quote marks
        if '"' in text:
            add(i, "straight double quotes", text, text.index('"'))
        if text.count("“") != text.count("”"):
            # A speech running into the next paragraph legitimately has no close.
            if not (text.count("“") == text.count("”") + 1 and text.rstrip().endswith(("”", "“")) is False
                    and i + 1 < len(paras) and paras[i + 1][0].startswith("“")):
                add(i, "unbalanced curly quotes", text)
        for m in re.finditer(r"“[^”]*‘[^’]*’[^”]*”", text):
            add(i, "nested quote inside dialogue", text, m.start())

        # Attribution
        trailing = re.search(r"[,!?][”\"]\s+(?:[A-Z][a-z]+(?: [A-Z][a-z]+)?|" + PRONOUNS + r")\s+(?:" + TAG_VERBS + r")\b", text)
        late_interrupt = re.search(r"[,!?…][”\"]\s+(?:[A-Z][a-z]+(?: [A-Z][a-z]+)?|" + PRONOUNS + r")\s+(?:" + INTERRUPT_VERBS + r")\b", text)
        if late_interrupt:
            add(i, "interruption announced after the words", text, max(0, late_interrupt.start() - 40))
        elif not has_quote and re.search(r"\b(?:" + INTERRUPT_VERBS + r")\b", text) \
                and i + 1 < len(paras) and paras[i + 1][0].lstrip().startswith(("“", '"')):
            add(i, "interruption in its own paragraph before the line", text)
        if trailing and not late_interrupt:
            add(i, "tag after quote", text, max(0, trailing.start() - 40))
        elif text.startswith(("“", '"')) and not late_interrupt:
            add(i, "line not identified before the quote", text)
        quotes_in_para = len(re.findall(r"“", text))
        tags_in_para = re.findall(r"\b([A-Z][a-z]+) (?:" + TAG_VERBS + r")\b", narration(text))
        if quotes_in_para > 1 and len(set(tags_in_para)) > 1:
            add(i, "possible second speaker in one paragraph", text)
        m = re.match(r"^([A-Z][a-z]+(?: [A-Z][a-z]+)?|" + PRONOUNS + r") (" + TAG_VERBS + r")\b([^“.]{0,80})“", text)
        if m:
            fronted_run += 1
            said_run = said_run + 1 if m.group(2) == "said" and not m.group(3).strip(" ,") else 0
            between = m.group(3).strip(" ,")
            if between and not re.fullmatch(r"\w+ly|[A-Z][a-z]+", between):
                add(i, "words between tag and quote", text)
            if re.fullmatch(STIFF_VERBS, m.group(2)):
                add(i, "stiff tag verb: " + m.group(2), text)
        else:
            fronted_run = 0
            said_run = 0 if has_quote else said_run
        if fronted_run == 4:
            add(i, "more than three fronted tags in a row", text)
        if m and said_run == 3:
            add(i, "three '[Name] said,' in a row", text)

        # Cut-off acted out: line ends in an ellipsis or dash and the next paragraph interrupts
        if re.search(r"(?:…|\.\.\.|—)[”\"]\s*$", text) and i + 1 < len(paras) and \
                re.search(r"\b(?:" + INTERRUPT_VERBS + r")\b", narration(paras[i + 1][0])):
            add(i, "cut-off acted out (narrate the interruption instead)", text, max(0, len(text) - 60))

        # Choice questions shaped as yes/no ("Am I to X or Y?")
        for q in re.finditer(r"(?:^|[“\"]|[.!?]\s)((?:Am|Is|Are|Was|Were|Do|Does|Did|Will|Would|Should|Shall|Can|Could|Have|Has|Must)\b[^?.!”]*\bor\b(?!,?\s+(?:am|is|are|was|were|do|does|did|will|would|should|shall|can|could|have|has|must|I|we|you|he|she|they|it)\b)[^?.!”]*\?)", text):
            add(i, "choice question shaped as yes/no", text, q.start(1))

        # Narration mechanics
        nar = narration(text)
        if "—" in text or " – " in text:
            add(i, "em dash", text, text.find("—") if "—" in text else text.find(" – "))
        for m in re.finditer(r"\d", text):
            add(i, "digits (write numbers as words)", text, max(0, m.start() - 20))
            break
        if "…" in nar or "..." in nar:
            add(i, "ellipsis outside dialogue", text)
        if re.search(r"[()\[\]]", text):
            add(i, "parentheses or brackets", text, re.search(r"[()\[\]]", text).start())
        for run in italics:
            add(i, "italics (invisible to TTS): " + run[:40], text)
        if not has_quote and len(re.findall(r"\w+", text)) <= 3:
            add(i, "very short narration paragraph", text)
        # Clipped narration: two or more short sentences in a row (cinematic lens)
        sents = [s for s in re.split(r"(?<=[.!?])\s+", nar.strip()) if re.search(r"\w", s)]
        run = 0
        for s in sents:
            run = run + 1 if len(re.findall(r"[\w’']+", s)) <= 5 else 0
            if run == 2:
                add(i, "clipped narration (short sentences in a row)", text, max(0, text.find(s) - 40))
                break
    return out, words


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    paras = load(sys.argv[1])
    findings, words = check(paras)
    if "--json" in sys.argv:
        print(json.dumps({"words": words, "paragraphs": len(paras), "findings": findings}, ensure_ascii=False, indent=1))
        return
    print(f"{sys.argv[1]}: {words} words, {len(paras)} paragraphs, {len(findings)} findings")
    for f in findings:
        print(f"¶{f['para']:>3}  {f['check']}: {f['excerpt']}")


if __name__ == "__main__":
    main()

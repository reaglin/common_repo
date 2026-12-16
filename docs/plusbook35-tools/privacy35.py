"""Add "Contributions from instructors" (Learning Core 3.5) to a book's privacy page on softwareplus.ai.
usage: python privacy35.py <site folder> <book name> <version>"""
import re, sys
from pathlib import Path

folder, name, ver = sys.argv[1], sys.argv[2], sys.argv[3]
p = Path(r"C:\Users\Ron\Source\repos\SoftwarePlus\site") / folder / "privacy" / "index.html"
s = p.read_text(encoding="utf-8")
if 'id="contributions"' in s:
    sys.exit(f"{folder}: already has the section")
s, n = re.subn(r"(Effective date: [^(<]*\(Version )[0-9.]+(\))", rf"\g<1>{ver}\2", s, count=1)
print("effective date version:", n)
collect = "<p><strong>Nothing, through the app.</strong> No personal information, usage data, device identifiers or location data are collected or transmitted."
if collect in s:
    s = s.replace(collect, collect + " The one file the app reads by itself, the instructors' contributions, is described under "
                  '<a href="#contributions">Contributions from instructors</a>.', 1)
    print("what we collect: pointer added")
else:
    print("what we collect: sentence not found (check by hand)")
section = f'''<h2 id="contributions">Contributions from instructors</h2>
        <p>Teachers can add their own examples, laboratories, exercises, explanations, review questions and resources to a page of the book. <strong>Reading them:</strong> when {name} starts and the computer is online, it reads one public file, <code>https://softwareplus.ai/{folder}/contributions.json</code>, holding the contributions Dr. Ron Eaglin has accepted. Like opening any web page, this shows the website the computer's internet address; <strong>nothing about the learner, their progress or notes is sent</strong>, and nothing is asked for. A copy of the last file read is kept in <code>%LOCALAPPDATA%\\SoftwarePlus\\{folder}\\</code> so the contributions also show offline; without it the book shows the copy it was installed with. A school can turn the read off by setting the environment variable <code>PLUSBOOK_OFFLINE=1</code>.</p>
        <p><strong>Sending one:</strong> <em>Contribute…</em> on the Feedback tab opens <code>softwareplus.ai/contribute/</code> in your web browser, with the program, version, page and tab in the address. What you write there, with your name, school and email, is sent only when you press <em>Send my contribution</em>, and goes to the same private list as feedback. If it is accepted it is published in the book and on its page on this site under CC BY 4.0, with your name and school unless you ask not to be credited. Your email address is never published. To have a contribution withdrawn, write to <a href="mailto:ron.eaglin@gmail.com">ron.eaglin@gmail.com</a>.</p>

        '''
m = re.search(r"<h2[^>]*>Network use</h2>\s*<p>", s)
if m:
    s = s[:m.start()] + section + s[m.start():]
    m = re.search(r"(<h2[^>]*>Network use</h2>\s*<p>)", s)
    rest = s[m.end():]
    s = s[:m.end()] + "Apart from reading the instructors' contributions at start-up (above), " + rest[0].lower() + rest[1:] \
        if rest.startswith(name + " ") is False and rest[:1].isupper() and not rest.startswith(name) \
        else s[:m.end()] + "Apart from reading the instructors' contributions at start-up (above), " + rest
    print("network use: section placed before it, sentence prefixed")
else:
    m = re.search(r'<h2 id="feedback">', s)
    s = s[:m.start()] + section + s[m.start():]
    print("no Network use heading: section placed before Feedback you send")
p.write_text(s, encoding="utf-8", newline="\n")
i = s.index("Apart from") if "Apart from" in s else s.index('id="contributions"')
print(s[i:i + 160])

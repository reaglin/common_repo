"""Move one PlusBook (HS or college) working copy to Learning Core 3.5.x and book version NEW (2026-12-15).
usage: python move35.py <repo dir> <new book version> <core version>
Changes: Directory.Build.props (Hs*Version, LearningCoreVersion) or csproj package versions; the content manifest's version and
minimumAppVersion (and a generator that writes them); tests asserting the old version; bundles content/<f>/contributions.json
from SoftwarePlus/site/<f>/contributions.json. Prints what it changed."""
import json, re, sys
from pathlib import Path

repo, new, core = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
site_root = Path(r"C:\Users\Ron\Source\repos\SoftwarePlus\site")
changed = []

def site_folder(repo, content_folder):
    """The book's folder on softwareplus.ai: LearningProgram.SiteFolder in its source, else the content folder."""
    import re as _re
    for cs in repo.glob("src/**/*.cs"):
        if "/obj/" in cs.as_posix() or "/bin/" in cs.as_posix():
            continue
        m = _re.search(r'SiteFolder\s*=\s*"([^"]+)"', cs.read_text(encoding="utf-8", errors="ignore"))
        if m:
            return m.group(1)
    return content_folder

def exe_name(repo):
    """The program's exe name: the AssemblyName (or project name) of the WinExe project under src/."""
    import re as _re
    for cs in sorted(repo.glob("src/*/*.csproj")):
        t = cs.read_text(encoding="utf-8", errors="ignore")
        if "WinExe" in t:
            m = _re.search(r"<AssemblyName>([^<]+)<", t)
            return m.group(1) if m else cs.stem
    return None

def sub(path: Path, pattern: str, repl: str, count=0):
    s = path.read_text(encoding="utf-8")
    t, n = re.subn(pattern, repl, s, count=count)
    if n:
        path.write_text(t, encoding="utf-8", newline="")
        changed.append(f"{path.relative_to(repo)} ({n})")
    return n

props = repo / "Directory.Build.props"
text = props.read_text(encoding="utf-8")
m = next((x for x in re.finditer(r"<([A-Z][A-Za-z]*Version)>([0-9][0-9.]*)<", text)
          if x.group(1) not in ("LearningCoreVersion", "AiManagerVersion", "LangVersion", "AssemblyVersion", "FileVersion")), None)
pv = re.search(r"<Version>([0-9.]+)<", text)
if m:
    old = m.group(2)
    sub(props, rf"<{m.group(1)}>[^<]+<", f"<{m.group(1)}>{new}<")
elif not pv:  # version kept in the App csproj
    app = next(repo.glob("src/*.App/*.csproj"))
    old = re.search(r"<Version>([0-9.]+)<", app.read_text(encoding="utf-8")).group(1)
    sub(app, r"<Version>[0-9.]+</Version>", f"<Version>{new}</Version>")
    sub(app, r"<AssemblyVersion>[0-9.]+</AssemblyVersion>", f"<AssemblyVersion>{new}.0</AssemblyVersion>")
    sub(app, r"<FileVersion>[0-9.]+</FileVersion>", f"<FileVersion>{new}.0</FileVersion>")
else:
    old = pv.group(1)
    sub(props, r"<Version>[0-9.]+</Version>", f"<Version>{new}</Version>")
    sub(props, r"<AssemblyVersion>[0-9.]+</AssemblyVersion>", f"<AssemblyVersion>{new}.0</AssemblyVersion>")
    sub(props, r"<FileVersion>[0-9.]+</FileVersion>", f"<FileVersion>{new}.0</FileVersion>")
if "<LearningCoreVersion>" in text:
    sub(props, r"<LearningCoreVersion>[^<]+<", f"<LearningCoreVersion>{core}<")
else:
    for cs in repo.glob("src/*/*.csproj"):
        sub(cs, r'(Include="Eaglin\.Learning\.[A-Za-z.]+" Version=")[0-9.]+(")', rf"\g<1>{core}\2")
    for cs in repo.glob("tests/*/*.csproj"):
        sub(cs, r'(Include="Eaglin\.Learning\.[A-Za-z.]+" Version=")[0-9.]+(")', rf"\g<1>{core}\2")

manifest = next(repo.glob("content/*/manifest.json"))
folder = manifest.parent.name
sub(manifest, r'("version":\s*")[0-9.]+(")', rf"\g<1>{new}\2", 1)
sub(manifest, r'("minimumAppVersion":\s*")[0-9.]+(")', rf"\g<1>{new}\2", 1)
for gen in list(repo.glob("tools/*.py")):
    s = gen.read_text(encoding="utf-8")
    if "minimumAppVersion" in s:
        sub(gen, rf'("version":\s*"){re.escape(old)}(")', rf"\g<1>{new}\2")
        sub(gen, rf'("minimumAppVersion":\s*"){re.escape(old)}(")', rf"\g<1>{new}\2")
for t in repo.glob("tests/**/*.cs"):
    if "/obj/" in t.as_posix() or "/bin/" in t.as_posix():
        continue
    sub(t, rf'Assert\.Equal\("{re.escape(old)}", ', f'Assert.Equal("{new}", ')

sitef = site_folder(repo, folder)
site = site_root / sitef / "contributions.json"
dest = manifest.parent / "contributions.json"
dest.write_text(site.read_text(encoding="utf-8") if site.exists()
                else json.dumps({"program": sitef, "contributions": []}, indent=2) + "\n", encoding="utf-8", newline="\n")
changed.append(f"{dest.relative_to(repo)} (bundled)")
print(f"{repo.name}: {old} -> {new}, core {core}, folder {folder}")
print("\n".join("  " + c for c in changed))

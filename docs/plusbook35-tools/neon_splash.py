"""Install Neon's splash art into a PlusBook (Ron, 2026-12-16).

Neon puts finished splash screens in repos/Neon_Images as
  <Repo>-splash.png      960 x 540, the title, "Loading the book..." and the "a PlusBook" logo drawn in
  <Repo>-splash-art.png  1920 x 1080, the same art without words (Store hero image and marketing)

    python docs/plusbook35-tools/neon_splash.py <RepoFolder> [--dry-run]

What it does:
  1. copies <Repo>-splash.png over the book's splash resource (the csproj's <Resource Include="...splash.png">);
  2. copies <Repo>-splash-art.png to store/images/HeroImage-1920x1080.png (the Partner Center 16:9 hero image);
  3. lists what still needs a person: generators that would draw over the splash (make-splash.py, make-assets.ps1),
     tests that pin the old splash size, and that the hand-test copy needs a rebuild (the splash is a WPF resource).
It changes nothing if Neon has no image for the book yet. Commit the result in the book's repo with the book's other work.
"""
import re, shutil, sys
from pathlib import Path

ROOT = Path(r"C:\Users\Ron\Source\repos")
NEON = ROOT / "Neon_Images"
SPLASH_SIZE, ART_SIZE = (960, 540), (1920, 1080)
# Neon names a few files by product, not by folder.
NEON_NAME = {"Statsitle": "StatisticsPlus", "PythonPlus": "PythonProgrammingPlus"}


def size(p):
    from PIL import Image
    with Image.open(p) as im:
        return im.size


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    if not args:
        sys.exit(__doc__)
    repo = ROOT / args[0]
    name = NEON_NAME.get(repo.name, repo.name)
    splash, art = NEON / f"{name}-splash.png", NEON / f"{name}-splash-art.png"
    if not splash.exists():
        print(f"{name}: Neon has no splash yet ({splash.name} not in Neon_Images); nothing changed.")
        return
    todo = []
    if size(splash) != SPLASH_SIZE:
        todo.append(f"{splash.name} is {size(splash)}, expected {SPLASH_SIZE}: ask Neon before using it")

    # 1. the splash resource
    targets = []
    for cs in repo.glob("src/*/*.csproj"):
        for m in re.finditer(r'<Resource\s+Include="([^"]*splash[^"]*\.png)"', cs.read_text(encoding="utf-8"), re.I):
            targets.append(cs.parent / m.group(1).replace("\\", "/"))
    if not targets:
        todo.append("no <Resource Include=\"...splash.png\"> in any src/*/*.csproj: the book has no splash yet (W.15)")
    for t in targets:
        print(f"{'would copy' if dry else 'copied'} {splash.name} -> {t.relative_to(repo)}")
        if not dry:
            shutil.copyfile(splash, t)

    # 2. the Store hero image
    if art.exists():
        if size(art) != ART_SIZE:
            todo.append(f"{art.name} is {size(art)}, expected {ART_SIZE}")
        # the book's own Store images folder (Statistics+ keeps them in resources/images/store)
        folder = next((f for f in [repo / "store" / "images", repo / "resources" / "images" / "store"] if f.is_dir()),
                      repo / "store" / "images")
        hero = folder / "HeroImage-1920x1080.png"
        print(f"{'would copy' if dry else 'copied'} {art.name} -> {hero.relative_to(repo)}")
        if not dry:
            hero.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(art, hero)
    else:
        todo.append(f"no {art.name} yet: the Store hero image is unchanged")

    # 3. what a person must still look at
    for g in list(repo.glob("packaging/*.py")) + list(repo.glob("packaging/*.ps1")) + list(repo.glob("tools/*.py")):
        t = g.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"splash\.png", t, re.I) and re.search(r"\.save\(|\.Save\(", t):
            todo.append(f"{g.relative_to(repo)} draws splash.png: make it keep Neon's image, or it will draw over it")
        if re.search(r"HeroImage", t) and re.search(r"\.save\(|\.Save\(", t) and "Neon_Images" not in t:
            todo.append(f"{g.relative_to(repo)} draws the hero image: make it copy Neon's art when present")
    for t in repo.glob("tests/**/*.cs"):
        s = t.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"splash", s, re.I) and re.search(r"Assert\.Equal\((560|320|1200|600),", s):
            todo.append(f"{t.relative_to(repo)} pins the old splash size: change it to 960 x 540 (and the byte cap to ~1 MB; "
                        f"the HS books ship ~600 KB splashes)")
    todo.append("rebuild the hand-test copy (manual-test\\) so it shows the new splash; the splash is compiled in")
    print("\nStill to do:" if todo else "")
    for t in todo:
        print(" -", t)


if __name__ == "__main__":
    main()

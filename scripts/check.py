#!/usr/bin/env python3
"""Check the repo before a commit: python3 scripts/check.py

Fails when the skill, the manifests or the docs disagree with each other.
Standard library only. Prints every problem, then exits 1 if there was one.
"""
import json
import re
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "ux-best-practices"
REFS = SKILL / "references"
NAME = "ux-best-practices"
# Reference files that describe how to work, not what an interface should do.
PROCESS_FILES = {"audit.md", "live-audit.md", "research.md", "sources.md"}
DOCS = ["README.md", "AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md", "CHANGELOG.md", "SECURITY.md"]

problems = []


def fail(where, message):
    problems.append(f"{where}: {message}")


def rel(path):
    return str(Path(path).relative_to(ROOT))


# ---------- markdown helpers ----------

def strip_code(text):
    """Blank out fenced code blocks so their contents are not read as links or headings."""
    return re.sub(r"^```.*?^```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S | re.M)


def headings(path):
    """[(level, text)] for every heading in a markdown file."""
    out = []
    for line in strip_code(path.read_text()).splitlines():
        m = re.match(r"^(#{1,6}) +(.+?)\s*$", line)
        if m:
            out.append((len(m.group(1)), m.group(2)))
    return out


def slug(text):
    """The anchor GitHub gives a heading."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # link text only
    text = text.replace("`", "").lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(path):
    seen, out = {}, set()
    for _, text in headings(path):
        s = slug(text)
        n = seen.get(s, 0)
        seen[s] = n + 1
        out.add(s if n == 0 else f"{s}-{n}")
    return out


def md_files():
    files = [SKILL / "SKILL.md"] + sorted(REFS.rglob("*.md"))
    files += [ROOT / d for d in DOCS if (ROOT / d).exists()]
    files += sorted((ROOT / ".github").rglob("*.md"))
    return files


# ---------- 1. frontmatter and the Codex metadata file ----------

def check_frontmatter():
    text = (SKILL / "SKILL.md").read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.S)
    if not m:
        return fail("SKILL.md", "no YAML frontmatter")
    fields = dict(re.findall(r"^([A-Za-z_-]+):[ \t]*(.*)$", m.group(1), flags=re.M))
    name, desc = fields.get("name", ""), fields.get("description", "")
    if name != NAME or name != SKILL.name:
        fail("SKILL.md", f"name is {name!r}; it must equal the folder name {SKILL.name!r}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        fail("SKILL.md", "name must be lowercase letters, digits and single hyphens, at most 64 characters")
    if not desc:
        fail("SKILL.md", "description is empty")
    if len(desc) > 1024:
        fail("SKILL.md", f"description is {len(desc)} characters; the Agent Skills limit is 1024")
    yaml = (SKILL / "agents" / "openai.yaml").read_text()
    for key in ("display_name", "short_description", "default_prompt"):
        if not re.search(rf'^  {key}: ".+"$', yaml, flags=re.M):
            fail("agents/openai.yaml", f"interface.{key} is missing or not a quoted string")
    if f"${NAME}" not in yaml:
        fail("agents/openai.yaml", f"default_prompt does not mention ${NAME}")


# ---------- 2. plugin manifests ----------

def check_manifests():
    def load(path):
        try:
            return json.loads(path.read_text())
        except (OSError, json.JSONDecodeError) as e:
            fail(rel(path), f"not readable as JSON: {e}")
            return None

    plugin = load(ROOT / ".claude-plugin" / "plugin.json")
    market = load(ROOT / ".claude-plugin" / "marketplace.json")
    if plugin is None or market is None:
        return
    if plugin.get("name") != NAME:
        fail("plugin.json", f"name must be {NAME!r}")
    if not plugin.get("description") or not plugin.get("author", {}).get("name"):
        fail("plugin.json", "description and author.name are required")
    if "version" in plugin:
        fail("plugin.json", "do not set version: without it, installed copies follow new commits")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", market.get("name", "")):
        fail("marketplace.json", "name must be letters, digits, '.', '_' or '-'")
    if not market.get("owner", {}).get("name"):
        fail("marketplace.json", "owner.name is required")
    entries = market.get("plugins") or []
    if [e.get("name") for e in entries] != [NAME]:
        fail("marketplace.json", f"plugins must hold one entry named {NAME!r}")
    for e in entries:
        if e.get("source") != "./":
            fail("marketplace.json", 'the entry\'s source must be "./" (the plugin is the repo root)')
        if "version" in e:
            fail("marketplace.json", "do not set version on the entry")


# ---------- 3. links, file names and named sections ----------

# File names the skill mentions as conventions in other people's repos, not as its own files.
CONVENTIONS = {"AGENTS.md", "CLAUDE.md", "README.md"}


def resolve(name, base):
    """A file a document names: relative to that document, to references/ or to the skill, or a unique file name."""
    for start in (base.parent, REFS, SKILL):
        p = (start / name).resolve()
        if p.is_file():
            return p
    hits = [p for p in SKILL.rglob("*") if p.is_file() and p.name == name]
    return hits[0] if len(hits) == 1 else None


def check_links():
    for path in md_files():
        text = strip_code(path.read_text())
        in_skill = SKILL in path.parents
        # [text](target) and <img src> / <a href>
        targets = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:src|href|srcset)="([^"]+)"', text)
        for target in targets:
            if re.match(r"^[a-z][a-z0-9+.-]*:", target):  # http:, mailto: and the like
                continue
            file_part, _, frag = target.partition("#")
            dest = path if not file_part else (path.parent / file_part).resolve()
            if not dest.exists():
                fail(rel(path), f"link to a missing file: {target}")
            elif in_skill and SKILL not in dest.parents:
                fail(rel(path), f"link leaves the skill folder, so it breaks once installed: {target}")
            elif frag and dest.suffix == ".md" and frag not in anchors(dest):
                fail(rel(path), f"link to a missing section: {target}")
        if not in_skill:
            continue
        # `file.md` in code, and `file.md` Section name
        for m in re.finditer(r"`([\w./-]+\.(?:md|yaml))`((?: [A-Z][\w'’-]*(?: [\w'’-]+)*)?)", text):
            if m.group(1) in CONVENTIONS:
                continue
            dest = resolve(m.group(1), path)
            if dest is None:
                fail(rel(path), f"names a file that does not exist: {m.group(1)}")
                continue
            words = m.group(2).split()
            if not words or dest.suffix != ".md":
                continue
            titles = {t.lower() for _, t in headings(dest)}
            if not any(" ".join(words[:n]).lower() in titles for n in range(len(words), 0, -1)):
                fail(rel(path), f"names a section that {dest.name} does not have: {' '.join(words)}")


# ---------- 4. source IDs ----------

def source_ids():
    rows = re.findall(r"^\| ([A-Z]+-?\d+) \|", (REFS / "sources.md").read_text(), flags=re.M)
    dupes = {i for i in rows if rows.count(i) > 1}
    if dupes:
        fail("sources.md", f"IDs listed twice: {', '.join(sorted(dupes))}")
    return rows


def check_sources(ids):
    known = set(ids)
    prefixes = sorted({re.match(r"[A-Z]+", i).group(0) for i in ids}, key=len, reverse=True)
    pattern = re.compile(rf"(?<![\w-])(?:{'|'.join(prefixes)})-?\d{{2,}}(?![\w-])")
    cited = set()
    for path in [SKILL / "SKILL.md"] + sorted(REFS.rglob("*.md")):
        if path.name == "sources.md":
            continue
        for line_no, line in enumerate(path.read_text().splitlines(), 1):
            for group in re.findall(r"\(([^()]*)\)", line):  # citations sit in brackets
                for token in pattern.findall(group):
                    cited.add(token)
                    if token not in known:
                        fail(f"{rel(path)}:{line_no}", f"cites {token}, which sources.md does not list")
    for line in (REFS / "sources.md").read_text().splitlines():
        m = re.match(r"^\| ([A-Z]+-?\d+) \|(.*)\|$", line)
        if not m:
            continue
        cells = [c.strip() for c in m.group(2).split("|")]
        if len(cells) != 5:
            fail("sources.md", f"{m.group(1)} has {len(cells) + 1} columns, expected 6")
            continue
        _title, owner, url, kind, checked = cells
        if not url or ("http" in url and not re.fullmatch(r"<https?://\S+>", url)):
            fail("sources.md", f"{m.group(1)} needs a URL in <angle brackets>, or words saying where the source is")
        if kind not in ("normative", "guidance", "research", "expert"):
            fail("sources.md", f"{m.group(1)} has evidence type {kind!r}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", checked):
            fail("sources.md", f"{m.group(1)} has no check date as YYYY-MM-DD")
        if not owner:
            fail("sources.md", f"{m.group(1)} has no owner")
    return sorted(known - cited)


# ---------- 5. numbers the docs state ----------

def facts(ids):
    topic_files = [p for p in sorted(REFS.rglob("*.md")) if p.name not in PROCESS_FILES]
    topics = 0
    for p in topic_files:
        hs = [h for h in headings(p) if h[0] in (2, 3)]
        for i, (level, _) in enumerate(hs):
            # a section with no subsections under it
            if level == 3 or i + 1 == len(hs) or hs[i + 1][0] == 2:
                topics += 1
    wcag = sum(1 for _, t in headings(REFS / "accessibility" / "wcag.md") if re.match(r"\d+\.\d+\.\d+ ", t))
    owners = {c.split("|")[3].strip() for c in (REFS / "sources.md").read_text().splitlines() if re.match(r"^\| [A-Z]+-?\d+ \|", c)}
    return {
        "sources": len(ids),
        "topics": topics,
        "wcag": wcag,
        "reference_files": len(list(REFS.rglob("*.md"))),
        "topic_files": len(topic_files),
        "publishers": len(owners),
    }


CLAIMS = [
    # (pattern with one number, fact, "exact" or "at least")
    (r"\b(\d+) sources\b", "sources", "exact"),
    (r"sources-(\d+)-", "sources", "exact"),
    (r"\b(\d+)\+ ", "topics", "at least"),
    (r"patterns-(\d+)%2B-", "topics", "at least"),
    (r"\b(\d+) sections\b", "topics", "exact"),
    (r"\b(\d+) (?:WCAG 2\.2 )?(?:success )?criteria\b", "wcag", "exact"),
    (r"\b(\d+) reference files\b", "reference_files", "exact"),
    (r"\b(\d+) topic files\b", "topic_files", "exact"),
    (r"\b(\d+) publishers\b", "publishers", "exact"),
]


def check_counts(f):
    for doc in DOCS:
        path = ROOT / doc
        if not path.exists() or doc == "CHANGELOG.md":  # the changelog records past counts
            continue
        text = path.read_text()
        for pattern, fact, mode in CLAIMS:
            for m in re.finditer(pattern, text):
                said, real = int(m.group(1)), f[fact]
                if (mode == "exact" and said != real) or (mode == "at least" and said > real):
                    fail(doc, f"says {m.group(0).strip()!r} but the skill has {real} ({fact})")


# ---------- 6. images ----------

def png_chunks(data):
    i, out = 8, []
    while i + 8 <= len(data):
        size, kind = struct.unpack(">I4s", data[i:i + 8])
        out.append(kind.decode("latin1"))
        i += 12 + size
    return out


def gif_has_comment(data):
    i = 13 + (3 * 2 ** ((data[10] & 7) + 1) if data[10] & 0x80 else 0)
    while i < len(data):
        block = data[i]
        if block == 0x3B:
            return False
        if block == 0x21:
            if data[i + 1] == 0xFE:
                return True
            i += 2
        elif block == 0x2C:
            flags = data[i + 9]
            i += 10 + (3 * 2 ** ((flags & 7) + 1) if flags & 0x80 else 0) + 1
        else:
            return False
        while data[i]:
            i += data[i] + 1
        i += 1
    return False


def check_images():
    readme = (ROOT / "README.md").read_text()
    used = set(re.findall(r'(?:src|srcset)="(assets/[^"]+)"', readme)) | set(re.findall(r"\]\((assets/[^)]+)\)", readme))
    for img in re.findall(r"<img\b[^>]*>", readme):
        if not re.search(r'\balt="[^"]{3,}"', img):
            fail("README.md", f"image without a real alt text: {img[:70]}")
    for path in sorted((ROOT / "assets").iterdir()):
        if f"assets/{path.name}" not in used:
            fail(rel(path), "not used by the README; remove it")
    for path in sorted((ROOT / "assets").iterdir()) + sorted((ROOT / ".github").glob("*.png")):
        data = path.read_bytes()
        if path.suffix == ".png":
            extra = set(png_chunks(data)) & {"tEXt", "iTXt", "zTXt", "eXIf", "tIME"}
            if extra:
                fail(rel(path), f"carries metadata ({', '.join(sorted(extra))}); strip it")
        elif path.suffix == ".gif":
            if gif_has_comment(data):
                fail(rel(path), "carries a comment block; strip it")
        else:
            fail(rel(path), "images here are PNG or GIF")
        if len(data) > 600_000:
            fail(rel(path), f"is {len(data) // 1000} kB; keep images under 600 kB")


# ---------- 7. the rest ----------

def check_misc():
    tracked = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
    for name in filter(None, tracked):
        path = ROOT / name
        if not path.is_file() or path.suffix in (".png", ".gif", ".jpg"):
            continue
        text = path.read_text(errors="replace")
        m = re.search(r"(/home/[a-z]|/Users/[A-Za-z]|[A-Z]:\\\\Users\\\\)", text)
        if m:
            fail(name, f"contains a home folder path ({m.group(0)}...)")
        if name.endswith(".md") and not name.startswith("skills/") and re.search("[–—]", text):
            fail(name, "contains an en or em dash; use a comma, a colon or two sentences")
    sh = subprocess.run(["sh", "-n", str(ROOT / "install.sh")], capture_output=True, text=True)
    if sh.returncode:
        fail("install.sh", f"does not parse: {sh.stderr.strip()}")
    claude = ROOT / "CLAUDE.md"
    if claude.exists() and claude.read_text().strip() != "@AGENTS.md":
        fail("CLAUDE.md", "must hold only the line @AGENTS.md")


def main():
    check_frontmatter()
    check_manifests()
    check_links()
    ids = source_ids()
    unused = check_sources(ids)
    f = facts(ids)
    check_counts(f)
    check_images()
    check_misc()
    print(f"sources {f['sources']} from {f['publishers']} publishers, sections {f['topics']}, "
          f"WCAG criteria {f['wcag']}, reference files {f['reference_files']} ({f['topic_files']} on topics)")
    if unused:
        print(f"note: {len(unused)} sources are listed but never cited: {', '.join(unused)}")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for p in problems:
            print(f"  {p}")
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())

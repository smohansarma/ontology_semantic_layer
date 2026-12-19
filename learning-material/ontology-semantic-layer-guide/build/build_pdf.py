#!/usr/bin/env python3
"""Compile the Ontology & Semantic Layer Markdown chapters into a formatted PDF via headless Chrome."""
import html
import pathlib
import re
import subprocess

ROOT = pathlib.Path("/home/mohan/ontology-semantic-layer-guide")
OUT_HTML = ROOT / "build" / "guide.html"
OUT_PDF = ROOT / "ontology-semantic-layer-guide.pdf"

CHAPTER_FILES = [
    "00-front-matter.md",
    "01-introduction-to-ontology.md",
    "02-competency-questions.md",
    "03-ontology-graph-modelling.md",
    "04-reusing-shared-vocabularies.md",
    "05-rdf-triples-iris-sparql.md",
    "06-rdfs-and-inference.md",
    "07-owl-advanced-rules.md",
    "08-shacl-validation.md",
    "09-ai-agent-grounding.md",
    "10-capstone-project.md",
    "11-hints-and-solutions.md",
    "12-glossary-and-references.md",
]

def inline_md(text: str) -> str:
    # Protect inline code first
    codes = []
    def save_code(m):
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{len(codes)-1}\x00"
    text = re.sub(r"`([^`]+)`", save_code, text)

    # Escape remaining HTML
    text = html.escape(text, quote=False)

    # Links [label](href)
    def repl_link(m):
        label, href = m.group(1), m.group(2)
        if href.startswith("file://"):
            # Print-friendly styling for local skill reference links
            return f'<span class="ref-link">{label}</span>'
        return f'<a href="{href}">{label}</a>'
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, text)

    # Bold + italic (allow nested *italic* inside **bold**)
    text = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<strong><em>\1</em></strong>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)

    # Color badges
    text = text.replace("<strong>[Source Skill Material]</strong>", '<span class="badge badge-source">Source Skill Material</span>')
    text = text.replace("<strong>[Source Skill Material + Adaptation]</strong>", '<span class="badge badge-mixed">Source Skill + Adaptation</span>')
    text = text.replace("<strong>[Newly Created Adaptation]</strong>", '<span class="badge badge-adapt">Newly Created Adaptation</span>')
    text = text.replace("<strong>[Specification Only — Not Executed]</strong>", '<span class="badge badge-spec">Spec Only · Not Executed</span>')

    # Restore inline code
    for i, c in enumerate(codes):
        text = text.replace(f"\x00CODE{i}\x00", c)
    return text

def render_svg_figure(alt: str, rel_path: str) -> str:
    svg_path = ROOT / rel_path
    if svg_path.exists() and svg_path.suffix.lower() == ".svg":
        svg = svg_path.read_text(encoding="utf-8")
        # Strip fixed width/height attributes so SVG scales crisply to page column
        return f'<figure class="diagram">{svg}<figcaption>{html.escape(alt)}</figcaption></figure>'
    return f'<p><em>[Diagram missing: {html.escape(rel_path)}]</em></p>'

def md_to_html(md_text: str) -> str:
    lines = md_text.splitlines()
    out = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]

        # Fenced code block
        m_fence = re.match(r"^```(\w*)\s*$", line)
        if m_fence:
            lang = m_fence.group(1) or "text"
            buf = []
            i += 1
            while i < n and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1  # skip closing ```
            code_html = html.escape("\n".join(buf))
            label = html.escape(lang.upper())
            out.append(f'<div class="code-wrap"><div class="code-lang">{label}</div><pre><code class="lang-{html.escape(lang)}">{code_html}</code></pre></div>')
            continue

        # Blank line
        if not line.strip():
            i += 1
            continue

        # Horizontal rule
        if re.match(r"^---+\s*$", line):
            out.append("<hr/>")
            i += 1
            continue

        # Image / SVG diagram line
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", line.strip())
        if m_img:
            out.append(render_svg_figure(m_img.group(1), m_img.group(2)))
            i += 1
            continue

        # Headings
        m_h = re.match(r"^(#{1,4})\s+(.*)$", line)
        if m_h:
            lvl = len(m_h.group(1))
            content = inline_md(m_h.group(2).strip())
            out.append(f"<h{lvl}>{content}</h{lvl}>")
            i += 1
            continue

        # Blockquote
        if line.startswith(">"):
            qbuf = []
            while i < n and lines[i].startswith(">"):
                qbuf.append(re.sub(r"^>\s?", "", lines[i]))
                i += 1
            paras = [inline_md(p.strip()) for p in "\n".join(qbuf).split("\n") if p.strip()]
            out.append("<blockquote>" + "<br/>".join(paras) + "</blockquote>")
            continue

        # Table
        if line.strip().startswith("|") and i + 1 < n and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lines[i + 1]):
            def split_row(r):
                return [c.strip() for c in r.strip().strip("|").split("|")]
            headers = split_row(line)
            i += 2  # skip header and separator
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            th = "".join(f"<th>{inline_md(h)}</th>" for h in headers)
            tbody = []
            for r in rows:
                tds = "".join(f"<td>{inline_md(c)}</td>" for c in r)
                tbody.append(f"<tr>{tds}</tr>")
            out.append(f'<table><thead><tr>{th}</tr></thead><tbody>{"".join(tbody)}</tbody></table>')
            continue

        # Unordered or ordered list (supports simple one-level nesting)
        if re.match(r"^(\s*)([-*]|\d+\.)\s+", line):
            def parse_list(idx):
                m0 = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[idx])
                base_indent = len(m0.group(1))
                ordered = m0.group(2).endswith(".")
                tag = "ol" if ordered else "ul"
                items = []
                while idx < n:
                    l = lines[idx]
                    if not l.strip():
                        # check if next non-empty line continues list at >= base_indent
                        j = idx + 1
                        while j < n and not lines[j].strip():
                            j += 1
                        if j < n and re.match(rf"^\s{{{base_indent},}}([-*]|\d+\.)\s+", lines[j]):
                            idx = j
                            continue
                        break
                    # Indented fenced code block attached to the previous list item
                    m_fc = re.match(rf"^\s{{{base_indent+1},}}```(\w*)\s*$", l)
                    if m_fc and items:
                        lang = m_fc.group(1) or "text"
                        f_indent = len(l) - len(l.lstrip())
                        idx += 1
                        buf = []
                        while idx < n and not re.match(r"^\s*```\s*$", lines[idx]):
                            raw = lines[idx]
                            buf.append(raw[f_indent:] if raw.startswith(" " * f_indent) else raw.lstrip())
                            idx += 1
                        idx += 1  # skip closing ```
                        code_html = html.escape("\n".join(buf))
                        block = f'<div class="code-wrap"><div class="code-lang">{html.escape(lang.upper())}</div><pre><code class="lang-{html.escape(lang)}">{code_html}</code></pre></div>'
                        items[-1] = items[-1][:-5] + block + "</li>"
                        continue
                    m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", l)
                    if not m:
                        # Non-list indented line attached to previous list item (e.g. note after code block)
                        if l.startswith(" " * (base_indent + 2)) and items:
                            items[-1] = items[-1][:-5] + f'<div class="li-note">{inline_md(l.strip())}</div></li>'
                            idx += 1
                            continue
                        break
                    ind = len(m.group(1))
                    is_ord = m.group(2).endswith(".")
                    if ind < base_indent or (ind == base_indent and is_ord != ordered):
                        break
                    if ind > base_indent:
                        sub_html, idx = parse_list(idx)
                        if items:
                            items[-1] = items[-1][:-5] + sub_html + "</li>"
                        continue
                    item_txt = [m.group(3)]
                    idx += 1
                    # continuation lines (indented text)
                    while idx < n:
                        nxt = lines[idx]
                        if not nxt.strip():
                            break
                        if re.match(r"^\s*```", nxt):
                            break
                        if re.match(r"^(\s*)([-*]|\d+\.)\s+", nxt):
                            break
                        if nxt.startswith(" " * (base_indent + 2)):
                            item_txt.append(nxt.strip())
                            idx += 1
                        else:
                            break
                    items.append(f"<li>{inline_md(' '.join(item_txt))}</li>")
                return f"<{tag}>{''.join(items)}</{tag}>", idx
            list_html, i = parse_list(i)
            out.append(list_html)
            continue

        # Paragraph (preserve line breaks between bold metadata lines like **Skill Step:** / **Video Evidence:**)
        pbuf = []
        while i < n and lines[i].strip() and not re.match(r"^(#{1,4}\s|```|---+|>\s?|\||!\[|[-*]\s|\d+\.\s)", lines[i]):
            pbuf.append(lines[i].strip())
            i += 1
        if pbuf:
            if len(pbuf) > 1 and all(p.startswith("**") and ":" in p[:36] for p in pbuf):
                out.append(f'<p class="meta-lines">' + "<br/>".join(inline_md(p) for p in pbuf) + "</p>")
            else:
                out.append(f"<p>{inline_md(' '.join(pbuf))}</p>")
        else:
            # Safety fallback to avoid infinite loop
            out.append(f"<p>{inline_md(lines[i])}</p>")
            i += 1

    return "\n".join(out)

CSS = """
@page {
  size: A4;
  margin: 14mm 14mm 15mm 14mm;
  @top-left {
    content: "Ontology & Semantic Layer — Beginner's Guide";
    font-family: 'Inter', 'Liberation Sans', sans-serif;
    font-size: 7.5pt;
    color: #64748B;
  }
  @top-right {
    content: "RDF · RDFS · OWL · SHACL · AI Grounding";
    font-family: 'Inter', 'Liberation Sans', sans-serif;
    font-size: 7.5pt;
    color: #64748B;
  }
  @bottom-left {
    content: "Grounded in /ontology-semantic-layer skill (v0.5.0 · specs not executed)";
    font-family: 'Inter', 'Liberation Sans', sans-serif;
    font-size: 7.2pt;
    color: #94A3B8;
  }
  @bottom-right {
    content: "Page " counter(page) " of " counter(pages);
    font-family: 'Inter', 'Liberation Sans', sans-serif;
    font-size: 7.5pt;
    font-weight: 600;
    color: #475569;
  }
}
@page :first {
  margin: 0;
  @top-left { content: none; }
  @top-right { content: none; }
  @bottom-left { content: none; }
  @bottom-right { content: none; }
}

* { box-sizing: border-box; }
body {
  font-family: 'Inter', 'Liberation Sans', 'DejaVu Sans', Arial, sans-serif;
  font-size: 8.75pt;
  line-height: 1.42;
  color: #1E293B;
  margin: 0;
  padding: 0;
}
.meta-lines {
  font-size: 8.1pt;
  color: #475569;
  line-height: 1.45;
  margin: 0 0 8px 0;
}
.li-note { margin-top: 3px; }

/* Cover Page */
.cover {
  width: 210mm;
  height: 297mm;
  background: linear-gradient(150deg, #0F172A 0%, #1E293B 55%, #312E81 100%);
  color: #FFFFFF;
  padding: 36mm 24mm 26mm 24mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  page-break-after: always;
}
.cover-eyebrow {
  display: inline-block;
  background: rgba(99, 102, 241, 0.28);
  border: 1px solid rgba(165, 180, 252, 0.5);
  color: #C7D2FE;
  padding: 5px 12px;
  border-radius: 999px;
  font-size: 8.5pt;
  font-weight: 700;
  letter-spacing: 0.8px;
  text-transform: uppercase;
  margin-bottom: 18px;
}
.cover h1 {
  font-size: 32pt;
  line-height: 1.12;
  font-weight: 800;
  margin: 0 0 14px 0;
  color: #FFFFFF;
  border: none;
  padding: 0;
}
.cover-sub {
  font-size: 13pt;
  line-height: 1.45;
  color: #CBD5E1;
  max-width: 145mm;
  margin-bottom: 24px;
}
.cover-stack {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin-top: 12px;
}
.cover-pill {
  background: rgba(255,255,255,0.1);
  border: 1px solid rgba(255,255,255,0.22);
  color: #E2E8F0;
  padding: 6px 12px;
  border-radius: 6px;
  font-size: 8.8pt;
  font-weight: 600;
}
.cover-meta {
  border-top: 1px solid rgba(255,255,255,0.2);
  padding-top: 16px;
  font-size: 9pt;
  color: #CBD5E1;
  line-height: 1.6;
}
.cover-meta strong { color: #FFFFFF; }
.cover-notice {
  margin-top: 14px;
  background: rgba(245, 158, 11, 0.16);
  border-left: 3px solid #F59E0B;
  padding: 10px 14px;
  border-radius: 4px;
  font-size: 8.5pt;
  color: #FEF3C7;
}

/* Chapter Sections */
section.chapter {
  page-break-before: always;
}
section.chapter:first-of-type {
  page-break-before: auto;
}

h1 {
  font-size: 16.5pt;
  font-weight: 800;
  color: #0F172A;
  border-bottom: 2.5px solid #4338CA;
  padding-bottom: 5px;
  margin: 0 0 9px 0;
  page-break-after: avoid;
}
h2 {
  font-size: 11.4pt;
  font-weight: 700;
  color: #1E293B;
  margin: 12px 0 5px 0;
  padding-left: 8px;
  border-left: 3px solid #6366F1;
  page-break-after: avoid;
}
h3 {
  font-size: 9.8pt;
  font-weight: 700;
  color: #334155;
  margin: 9px 0 3px 0;
  page-break-after: avoid;
}
h4 {
  font-size: 9.1pt;
  font-weight: 700;
  color: #475569;
  margin: 8px 0 3px 0;
  page-break-after: avoid;
}

p { margin: 4px 0 5.5px 0; }
ul, ol { margin: 3px 0 6px 0; padding-left: 19px; }
li { margin-bottom: 2.2px; }
hr { border: none; border-top: 1px solid #E2E8F0; margin: 10px 0; }

/* Inline & Code Blocks */
code {
  font-family: 'JetBrains Mono', 'Liberation Mono', 'DejaVu Sans Mono', monospace;
  font-size: 8.2pt;
  background: #F1F5F9;
  color: #0F172A;
  padding: 1px 4px;
  border-radius: 3px;
  border: 1px solid #E2E8F0;
}
.code-wrap {
  margin: 5px 0 7px 0;
  border: 1px solid #CBD5E1;
  border-radius: 6px;
  overflow: hidden;
  page-break-inside: avoid;
}
.code-lang {
  background: #1E293B;
  color: #C7D2FE;
  font-family: 'JetBrains Mono', 'Liberation Mono', monospace;
  font-size: 6.8pt;
  font-weight: 700;
  letter-spacing: 0.7px;
  padding: 2.5px 9px;
}
pre {
  margin: 0;
  padding: 6px 10px;
  background: #F8FAFC;
  overflow-x: hidden;
  white-space: pre-wrap;
  word-break: break-word;
}
pre code {
  background: transparent;
  border: none;
  padding: 0;
  font-size: 7.7pt;
  line-height: 1.38;
  color: #0F172A;
}

/* Blockquotes & Callouts */
blockquote {
  margin: 8px 0 10px 0;
  padding: 8px 12px;
  background: #EEF2FF;
  border-left: 3.5px solid #4338CA;
  border-radius: 0 6px 6px 0;
  color: #1E293B;
  font-size: 9pt;
  page-break-inside: avoid;
}

/* Tables */
table {
  width: 100%;
  border-collapse: collapse;
  margin: 8px 0 12px 0;
  font-size: 8.3pt;
  page-break-inside: auto;
}
thead { display: table-header-group; }
tr { page-break-inside: avoid; }
th {
  background: #1E293B;
  color: #FFFFFF;
  text-align: left;
  padding: 6px 8px;
  font-weight: 700;
  border: 1px solid #1E293B;
}
td {
  padding: 5px 8px;
  border: 1px solid #CBD5E1;
  vertical-align: top;
}
tbody tr:nth-child(even) td { background: #F8FAFC; }

/* Figures & SVGs */
figure.diagram {
  margin: 10px 0 12px 0;
  text-align: center;
  page-break-inside: avoid;
}
figure.diagram svg {
  width: 100% !important;
  height: auto !important;
  display: block;
}
figcaption {
  font-size: 8pt;
  color: #475569;
  font-style: italic;
  margin-top: 4px;
}

/* Badges */
.badge {
  display: inline-block;
  padding: 1.5px 6px;
  border-radius: 4px;
  font-size: 7.4pt;
  font-weight: 700;
  letter-spacing: 0.2px;
  vertical-align: middle;
}
.badge-source { background: #EEF2FF; color: #3730A3; border: 1px solid #A5B4FC; }
.badge-mixed  { background: #F0FDFA; color: #115E59; border: 1px solid #5EEAD4; }
.badge-adapt  { background: #FFFBEB; color: #92400E; border: 1px solid #FCD34D; }
.badge-spec   { background: #FFF1F2; color: #9F1239; border: 1px solid #FDA4AF; }
.ref-link { color: #4338CA; font-weight: 600; }
a { color: #4338CA; text-decoration: none; }
"""

COVER_HTML = """
<div class="cover">
  <div>
    <div class="cover-eyebrow">Beginner-Friendly Technical Guide</div>
    <h1>Ontology &amp; Semantic Layer</h1>
    <div class="cover-sub">
      A step-by-step tutorial on building formal, shared domain models and grounding AI agents using
      <strong>RDF, RDFS, OWL, SHACL</strong>, and <strong>deterministic SQL mappings</strong> —
      illustrated continuously through an e-commerce order and returns system.
    </div>
    <div class="cover-stack">
      <div class="cover-pill">8-Step Skill Workflow</div>
      <div class="cover-pill">9 Guided Chapters</div>
      <div class="cover-pill">10 Vector Diagrams</div>
      <div class="cover-pill">Complete Turtle / SPARQL / SHACL</div>
      <div class="cover-pill">Capstone + Hints &amp; Solutions</div>
    </div>
  </div>
  <div class="cover-meta">
    <div><strong>Primary Source:</strong> Installed <code>/ontology-semantic-layer</code> skill (<code>v0.5.0</code>)</div>
    <div><strong>Source Talk:</strong> <em>Ontologies 101: RDF, OWL, SHACL and the semantic layer</em> (39:10, with commentary from Steve Ash &amp; R.V. Guha)</div>
    <div><strong>Editable Sources:</strong> Modular Markdown files, standalone <code>examples/</code>, and vector SVGs in <code>assets/diagrams/</code></div>
    <div class="cover-notice">
      <strong>Source Discipline &amp; Verification Notice:</strong> The installed skill records <code>0/8</code> steps executed in <code>verification.json</code> (unverifiable-by-execution in a sandbox). No RDF/SPARQL/RDFS/OWL/SHACL engine or live database is installed in this environment. Code blocks were checked statically for prefix/syntax hygiene only and are labeled as specification templates rather than executed results.
    </div>
  </div>
</div>
"""

def build():
    sections = []
    for fname in CHAPTER_FILES:
        md_text = (ROOT / fname).read_text(encoding="utf-8")
        body_html = md_to_html(md_text)
        sections.append(f'<section class="chapter" id="{fname[:-3]}">\n{body_html}\n</section>')

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Ontology &amp; Semantic Layer — Beginner's Guide</title>
<style>{CSS}</style>
</head>
<body>
{COVER_HTML}
{"".join(sections)}
</body>
</html>
"""
    OUT_HTML.write_text(full_html, encoding="utf-8")
    print(f"Wrote HTML: {OUT_HTML} ({OUT_HTML.stat().st_size:,} bytes)")

    cmd = [
        "google-chrome",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        f"--print-to-pdf={OUT_PDF}",
        "--no-pdf-header-footer",
        f"file://{OUT_HTML}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    print(f"Wrote PDF:  {OUT_PDF} ({OUT_PDF.stat().st_size:,} bytes)")

if __name__ == "__main__":
    build()

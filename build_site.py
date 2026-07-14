#!/usr/bin/env python3
"""Build the AVS Agentic Screenwriting GitHub Pages site."""

from __future__ import annotations

import html
import re
import shutil
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
WEB = ROOT / "web"
BASE_URL = "https://williamproctor.github.io/avs-agentic-screenwriting-guides"


@dataclass(frozen=True)
class Guide:
    number: int
    phase: str
    title: str
    subtitle: str
    description: str
    filename: str
    source_html: str
    source_pdf: str
    download_name: str


GUIDES = [
    Guide(
        1,
        "Foundation",
        "Build the Folder Before the First Scene",
        "Give the agent AVS evidence. Keep the writer in charge.",
        "Set up the team brief, working agreement, rubric, and version history before asking an agent to review a scene.",
        "01-build-the-folder.html",
        "AVS Agentic Screenwriting Guide - revised.html",
        "AVS Agentic Screenwriting Guide - revised.pdf",
        "guide-01-build-the-folder.pdf",
    ),
    Guide(
        2,
        "Calibration",
        "Keep Score Before You Trust the Read",
        "See what self-coverage catches, misses, and overcalls.",
        "Save the agent's concerns before review, compare them with human notes, and record catches, misses, false alarms, and unresolved cases.",
        "02-keep-score.html",
        "AVS Agentic Screenwriting Guide 02 - Keep Score Before You Trust the Read.html",
        "AVS Agentic Screenwriting Guide 02 - Keep Score Before You Trust the Read.pdf",
        "guide-02-keep-score.pdf",
    ),
    Guide(
        3,
        "Procedure",
        "File the Workflow, Not the Conversation",
        "Save a reviewed success as a procedure the team can run again.",
        "After a second reviewed success, save the steps, files, stop conditions, and approval points in one reusable procedure.",
        "03-file-the-workflow.html",
        "AVS Agentic Screenwriting Guide 03 - File the Workflow, Not the Conversation.html",
        "AVS Agentic Screenwriting Guide 03 - File the Workflow, Not the Conversation.pdf",
        "guide-03-file-the-workflow.pdf",
    ),
    Guide(
        4,
        "Development",
        "Stress-Test the Story Before the Pages",
        "Pressure-test premises and outlines while the writer keeps every story choice.",
        "Check a premise or outline against the story bible and source log, then identify up to three supported risks before revising pages.",
        "04-stress-test-the-story.html",
        "AVS Agentic Screenwriting Guide 04 - Stress-Test the Story Before the Pages.html",
        "AVS Agentic Screenwriting Guide 04 - Stress-Test the Story Before the Pages.pdf",
        "guide-04-stress-test-the-story.pdf",
    ),
    Guide(
        5,
        "Pre-approval",
        "Widen the Room Before Approval Day",
        "Test a draft with independent reads before it goes up for approval.",
        "Address one note through an approved revision, compare isolated coverage passes, and assemble the files an approver needs.",
        "05-widen-the-room.html",
        "AVS Agentic Screenwriting Guide 05 - Widen the Room Before Approval Day.html",
        "AVS Agentic Screenwriting Guide 05 - Widen the Room Before Approval Day.pdf",
        "guide-05-widen-the-room.pdf",
    ),
    Guide(
        6,
        "Stewardship",
        "Share the Brain; Keep It Sharp",
        "Share the working folder without losing its evidence, rules, or history.",
        "Review proposed workflow changes, preserve raw notes, condense outdated context, and onboard the next writer from approved exemplars.",
        "06-share-the-brain.html",
        "AVS Agentic Screenwriting Guide 06 - Share the Brain - Keep It Sharp.html",
        "AVS Agentic Screenwriting Guide 06 - Share the Brain - Keep It Sharp.pdf",
        "guide-06-share-the-brain.pdf",
    ),
]


def extract_guide_fragments(source_path: Path) -> tuple[str, str]:
    source = source_path.read_text(encoding="utf-8")
    masthead_match = re.search(
        r'(<header class="masthead">.*?</header>)', source, flags=re.DOTALL
    )
    sheets = re.findall(
        r'(<section class="sheet" id="page-[12]".*?</section>)',
        source,
        flags=re.DOTALL,
    )
    if not masthead_match or len(sheets) != 2:
        raise ValueError(f"Could not extract masthead and two sheets from {source_path}")
    return masthead_match.group(1), "\n".join(sheets)


def topbar(prefix: str, current: str | None = None) -> str:
    guides_current = ' aria-current="page"' if current == "guides" else ""
    about_current = ' aria-current="page"' if current == "about" else ""
    return f"""
  <header class="topbar">
    <a class="brand" href="{prefix}index.html">
      <span class="brand-mark">AVS</span>
      <span class="brand-name">Agentic Screenwriting Field Guides</span>
    </a>
    <nav class="topnav" aria-label="Primary navigation">
      <a href="{prefix}index.html#guides"{guides_current}>Guides</a>
      <a href="{prefix}index.html#about"{about_current}>About</a>
    </nav>
  </header>"""


def series_nav(active: int | None, from_guide: bool) -> str:
    links = []
    for guide in GUIDES:
        href = guide.filename if from_guide else f"guides/{guide.filename}"
        current = ' aria-current="page"' if guide.number == active else ""
        links.append(
            f"""
        <li>
          <a href="{href}"{current}>
            <span class="nav-number">{guide.number:02d}</span>
            <span class="nav-copy">
              <span class="nav-title">{html.escape(guide.title)}</span>
              <span class="nav-phase">{html.escape(guide.phase)}</span>
            </span>
          </a>
        </li>"""
        )
    return f"""
    <nav class="series-nav" aria-label="Series navigation">
      <p class="series-nav-label">Six-guide series</p>
      <ol>{''.join(links)}
      </ol>
    </nav>"""


def mobile_series_nav(active: int) -> str:
    links = []
    for guide in GUIDES:
        current = ' aria-current="page"' if guide.number == active else ""
        links.append(
            f'<a href="{guide.filename}"{current}>{guide.number:02d} · '
            f"{html.escape(guide.title)}</a>"
        )
    return f"""
    <details class="mobile-series">
      <summary>Guide {active} of 6 · Jump to another guide</summary>
      <nav aria-label="Mobile series navigation">{''.join(links)}</nav>
    </details>"""


def document_head(
    title: str,
    description: str,
    canonical_path: str,
    asset_prefix: str,
) -> str:
    canonical = f"{BASE_URL}/{canonical_path}".rstrip("/")
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{html.escape(description, quote=True)}">
  <meta name="theme-color" content="#f7f3ea">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{html.escape(title, quote=True)}">
  <meta property="og:description" content="{html.escape(description, quote=True)}">
  <meta property="og:url" content="{canonical}">
  <link rel="canonical" href="{canonical}">
  <link rel="stylesheet" href="{asset_prefix}assets/site.css">
  <script src="{asset_prefix}assets/site.js" defer></script>
  <title>{html.escape(title)} · AVS Field Guides</title>
</head>"""


def guide_page(guide: Guide, masthead: str, sheets: str) -> str:
    previous = GUIDES[guide.number - 2] if guide.number > 1 else None
    following = GUIDES[guide.number] if guide.number < len(GUIDES) else None

    pagination = []
    if previous:
        pagination.append(
            f"""
      <a href="{previous.filename}">
        <span class="pagination-label">Previous · Guide {previous.number}</span>
        <span class="pagination-title">{html.escape(previous.title)}</span>
      </a>"""
        )
    else:
        pagination.append(
            """
      <a href="../index.html">
        <span class="pagination-label">Series home</span>
        <span class="pagination-title">All six field guides</span>
      </a>"""
        )

    if following:
        pagination.append(
            f"""
      <a class="next" href="{following.filename}">
        <span class="pagination-label">Next · Guide {following.number}</span>
        <span class="pagination-title">{html.escape(following.title)}</span>
      </a>"""
        )
    else:
        pagination.append(
            """
      <a class="next" href="../index.html#guides">
        <span class="pagination-label">All six guides</span>
        <span class="pagination-title">Choose the guide your team needs</span>
      </a>"""
        )

    return f"""{document_head(
        guide.title,
        guide.description,
        f"guides/{guide.filename}",
        "../",
    )}
<body>
  <a class="skip-link" href="#main-content">Skip to guide</a>
{topbar("../", "guides")}
  <div class="site-shell">
{series_nav(guide.number, True)}
    <main class="content" id="main-content">
      <div class="guide-toolbar">
        <div class="breadcrumb"><a href="../index.html">Field guides</a> / Guide {guide.number}</div>
        <div class="guide-actions">
          <a class="button" href="../downloads/{guide.download_name}" download>Download PDF</a>
          <a class="button button-primary" href="#page-1">Read guide</a>
        </div>
      </div>
{mobile_series_nav(guide.number)}
      <article class="guide-content">
{masthead}
{sheets}
      </article>
      <nav class="guide-pagination" aria-label="Previous and next guides">
{''.join(pagination)}
      </nav>
    </main>
  </div>
  <footer class="site-footer">
    AVS · Audio Video Services · Agentic Screenwriting Field Guides
  </footer>
</body>
</html>
"""


def guide_card(guide: Guide) -> str:
    searchable = f"{guide.number} {guide.phase} {guide.title} {guide.subtitle} {guide.description}"
    return f"""
        <a class="guide-card" href="guides/{guide.filename}" data-guide-card data-search="{html.escape(searchable, quote=True)}">
          <span class="guide-card-number">Guide {guide.number:02d} · {html.escape(guide.phase)}</span>
          <h3>{html.escape(guide.title)}</h3>
          <p>{html.escape(guide.description)}</p>
          <span class="guide-card-meta"><span>Two pages</span><span>Downloadable PDF</span></span>
        </a>"""


def index_page() -> str:
    cards = "".join(guide_card(guide) for guide in GUIDES)
    return f"""{document_head(
        "Agentic Screenwriting",
        "Set up evidence files, test agent coverage against human notes, and save approved workflows. The writer keeps every story decision.",
        "",
        "",
    )}
<body>
  <a class="skip-link" href="#main-content">Skip to guides</a>
{topbar("", "guides")}
  <main class="site-shell landing-shell" id="main-content">
    <section class="hero" aria-labelledby="site-title">
      <p class="hero-kicker">AVS · Screenwriting Team</p>
      <h1 id="site-title">Agentic Screenwriting Field Guides</h1>
      <p class="hero-copy">AVS puts agents around the writing, not in the writer's chair. These six guides show how to organize evidence, test coverage, and carry out approved work while every story decision stays with the writer.</p>
      <div class="hero-actions">
        <a class="button button-primary" href="guides/{GUIDES[0].filename}">Start with Guide 1</a>
        <a class="button" href="#guides">Browse all guides</a>
      </div>
    </section>

    <section class="field-guides" id="field-guides" aria-labelledby="field-guides-title">
      <div class="section-header">
        <h2 id="field-guides-title">Agentic Field Guides</h2>
        <p>Practical guides for putting agents around specialized work while keeping people in charge.</p>
      </div>
      <div class="field-guide-grid">
        <a class="guide-card field-guide-card" href="guides/03-file-the-workflow.html">
          <span class="guide-card-number">For Screenwriters</span>
          <h3>File the Workflow, Not the Conversation</h3>
          <p>Turn a reviewed success into a reusable procedure with named inputs, approval points, and stop conditions.</p>
          <span class="guide-card-meta"><span>Read the field guide</span><span aria-hidden="true">→</span></span>
        </a>
      </div>
    </section>

    <section class="library" id="guides" aria-labelledby="library-title">
      <div class="section-header">
        <h2 id="library-title">The six-guide series</h2>
        <p>Read in order from folder setup through team handoff, or jump to the stage your team needs now.</p>
      </div>
      <div class="guide-grid">{cards}
      </div>
    </section>

    <section class="about" id="about" aria-labelledby="about-title">
      <h2 id="about-title">What this series protects</h2>
      <div class="about-copy">
        <p>Use agents to organize evidence, test alternatives, trace consequences, and carry out approved mechanical work. Writers make the story decisions, and the team's files remain the record.</p>
        <p>Keep raw evidence intact and label uncertainty. Preview creative changes before applying them, and require a person to approve changes and anything sent outside AVS.</p>
      </div>
    </section>
  </main>
  <footer class="site-footer">
    AVS · Audio Video Services · Agentic Screenwriting Field Guides
  </footer>
</body>
</html>
"""


def not_found_page() -> str:
    return f"""{document_head(
        "Guide page missing",
        "We could not find that AVS field guide page. Open the guide library to choose another.",
        "404.html",
        "",
    )}
<body>
{topbar("", None)}
  <main class="site-shell landing-shell" id="main-content">
    <section class="hero">
      <p class="hero-kicker">404 · Page not found</p>
      <h1>We couldn't find that page.</h1>
      <p class="hero-copy">Open the six-guide library and choose the guide your team needs.</p>
      <div class="hero-actions"><a class="button button-primary" href="index.html">View all guides</a></div>
    </section>
  </main>
</body>
</html>
"""


def build() -> None:
    assets = DOCS / "assets"
    guides_dir = DOCS / "guides"
    downloads = DOCS / "downloads"

    for generated_dir in (assets, guides_dir):
        if generated_dir.exists():
            shutil.rmtree(generated_dir)
        generated_dir.mkdir(parents=True)
    downloads.mkdir(parents=True, exist_ok=True)

    shutil.copy2(WEB / "site.css", assets / "site.css")
    shutil.copy2(WEB / "site.js", assets / "site.js")

    (DOCS / "index.html").write_text(index_page(), encoding="utf-8")
    (DOCS / "404.html").write_text(not_found_page(), encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n",
        encoding="utf-8",
    )

    sitemap_urls = [f"{BASE_URL}/"]
    for guide in GUIDES:
        source_html = ROOT / guide.source_html
        if not source_html.exists():
            raise FileNotFoundError(source_html)
        masthead, sheets = extract_guide_fragments(source_html)
        (guides_dir / guide.filename).write_text(
            guide_page(guide, masthead, sheets),
            encoding="utf-8",
        )
        sitemap_urls.append(f"{BASE_URL}/guides/{guide.filename}")

        source_pdf = ROOT / guide.source_pdf
        if source_pdf.exists():
            shutil.copy2(source_pdf, downloads / guide.download_name)
        elif not (downloads / guide.download_name).exists():
            raise FileNotFoundError(source_pdf)

    sitemap = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    sitemap.extend(f"  <url><loc>{url}</loc></url>" for url in sitemap_urls)
    sitemap.append("</urlset>")
    (DOCS / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")

    print(f"Built {len(GUIDES)} guides in {DOCS}")


if __name__ == "__main__":
    build()

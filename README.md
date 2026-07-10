# AVS Agentic Screenwriting Field Guides

A six-guide website for building an evidence-grounded agentic screenwriting practice without handing over authorship or judgment.

## Read the series

https://williamproctor.github.io/avs-agentic-screenwriting-guides/

## Guides

1. Build the Folder Before the First Scene
2. Keep Score Before You Trust the Read
3. File the Workflow, Not the Conversation
4. Stress-Test the Story Before the Pages
5. Widen the Room Before Approval Day
6. Share the Brain; Keep It Sharp

Each guide is available as a responsive web page and a downloadable two-page PDF.

## Build locally

```bash
python3 build_site.py
python3 -m http.server 8000 --directory docs
```

The site is generated into `docs/`, which is published through GitHub Pages.

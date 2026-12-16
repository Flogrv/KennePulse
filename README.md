# KennelPulse

Dog welfare monitoring for shelters and boarding kennels. The January 2027 milestone covers a simulated software demo. This repository currently contains the plan and technical design.

[Technical follow-up](docs/index.md) · [Roadmap](docs/roadmap.md) · [Architecture](docs/architecture.md) · [Demo checks](docs/demo.md) · [GitHub milestone](https://github.com/Flogrv/KennePulse/milestone/1)

## January requirements

[Download the five-page PDF](deliverables/KennelPulse_CDC_January_2027.pdf) · [Read online](docs/requirements.md) · [Edit the LaTeX version](deliverables/latex/KennelPulse_CDC_January_2027.tex)

The PDF keeps the original print layout. The editable LaTeX edition uses the same content and bundled Fredoka and Nunito fonts. From `deliverables/latex`, run `xelatex KennelPulse_CDC_January_2027.tex` twice to place the page footers.

## Read the documentation locally

With Python 3.12 and uv, run from the repository root.

```sh
uv venv --python 3.12
uv pip install -r requirements-docs.txt
.venv/bin/mkdocs build --strict
.venv/bin/mkdocs serve
```

Open http://127.0.0.1:8000. The Markdown files and Mermaid diagrams can also be read on GitHub.

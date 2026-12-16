# KennelPulse

Dog welfare monitoring for shelters and boarding kennels. The 21 January 2027 demo pairs Node-RED on a laptop with a React Native app on a phone. The first local prototype replays sensor readings and calculates alerts in a terminal.

[Technical follow-up](docs/index.md) · [Roadmap](docs/roadmap.md) · [Architecture](docs/architecture.md) · [Demo checks](docs/demo.md) · [GitHub milestone](https://github.com/Flogrv/KennePulse/milestone/1)

**Deadline · Thursday 21 January 2027.** Finish the complete phone demo by 15 January, rehearse on 18 January, save two test runs on 19 January and record the video on 20 January.

## Run the Node-RED demo

Import [kennelpulse.json](node-red/kennelpulse.json) in Node-RED, click **Deploy**, open Debug and press **Start demo**. The flow sends 65 simulated readings to Debug over 110 seconds. It uses only built-in nodes.

To forward readings to the planned local API, start Node-RED with `KENNELPULSE_API_URL` set to the API origin, for example `http://127.0.0.1:8000`. The flow appends `/api/v1/readings`. Leave the variable unset for Debug only.

Run `node --test tests/test_flow.mjs` with Node.js 22+ and Python 3.12+ to compare every generated event with the reference sequence.

## Run the Python reference sequence

Use Python 3.12 or newer from the repository root. No hardware, network or third-party packages are required.

```sh
python3 -m kennelpulse.demo
python3 -m unittest discover -s tests -v
```

The replay starts fresh on every run. Rex moves from Calm to Watch and Alert. When his sensor goes silent the last alert stays visible. Luna and Milo continue reporting. These synthetic thresholds are for testing only.

- Add `--live` for one sample every five seconds. Stop with Ctrl+C and run again to reset.
- Add `--json` to print the raw v1 events, one per line. The default fast replay uses a fixed clock for repeatable tests.
- The React Native app, HTTP API, SQLite storage and incident acknowledgements remain to be built. The terminal checks the scoring rules only.

## January requirements

[Download the five-page PDF](deliverables/KennelPulse_CDC_January_2027.pdf) · [LaTeX PDF](deliverables/KennelPulse_CDC_January_2027_LaTeX.pdf) · [Read online](docs/requirements.md) · [Edit the LaTeX version](deliverables/latex/KennelPulse_CDC_January_2027.tex)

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

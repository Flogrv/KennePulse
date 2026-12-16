# January 2027 roadmap

**Target · Friday 29 January** — On a phone, a carer sees which dog needs attention, acknowledges one incident and watches the kennel recover. Run the whole sequence on a laptop with simulated readings.

[GitHub milestone](https://github.com/Flogrv/KennePulse/milestone/1) · [Architecture](architecture.md) · [Acceptance checklist](demo.md)

Proposed leads coordinate each issue. Start UI and scoring against fixtures while ingestion is built. Only the first ten issues count towards demo readiness.

| Week | Deliverable | Proposed lead | Depends on |
|---|---|---|---|
| 4–8 Jan | [#1 Define telemetry and API fixtures](https://github.com/Flogrv/KennePulse/issues/1) | Florian | Start here |
| 4–8 Jan | [#2 Simulate three independent kennels](https://github.com/Flogrv/KennePulse/issues/2) | Mattis | #1 |
| 4–8 Jan | [#3 Build the mobile kennel overview from fixtures](https://github.com/Flogrv/KennePulse/issues/3) | Yanis | #1 |
| 4–8 Jan | [#4 Prepare the demo data and acceptance scenarios](https://github.com/Flogrv/KennePulse/issues/4) | Theo | Start here |
| 11–15 Jan | [#5 Ingest and persist simulated readings locally](https://github.com/Flogrv/KennePulse/issues/5) | Florian | #1, #2 |
| 11–15 Jan | [#6 Implement explainable Calm, Watch and Alert rules](https://github.com/Flogrv/KennePulse/issues/6) | Gabriel | #1, #4 |
| 11–15 Jan | [#7 Connect the live dashboard and history](https://github.com/Flogrv/KennePulse/issues/7) | Yanis + Florian | #3, #5, #6 |
| 18–22 Jan | [#8 Track a single incident through recovery](https://github.com/Flogrv/KennePulse/issues/8) | Gabriel + Florian | #5, #6 |
| 18–22 Jan | [#9 Show and acknowledge incidents on mobile web](https://github.com/Flogrv/KennePulse/issues/9) | Yanis | #7, #8 |
| 25–29 Jan | [#10 Rehearse and release the offline demo](https://github.com/Flogrv/KennePulse/issues/10) | Theo + team | #2, #7, #9 |
| 25–29 Jan | [#11 Stretch · Add a read-only owner preview](https://github.com/Flogrv/KennePulse/issues/11) | Yanis | #9 |
| 25–29 Jan | [#12 Stretch · Replay telemetry over local MQTT](https://github.com/Flogrv/KennePulse/issues/12) | Florian + Mattis | #5, #8 |

## Working agreement

Start with #1 and #4 in parallel. Use the same fixtures for the simulator, scoring tests and UI. Each issue closes after review with a test result or screenshot demonstrating its acceptance criteria. GitHub issues carry current status. The dates above are targets.

Reserve the final week for integration fixes and rehearsal. Only attempt #11 or #12 after the first successful full rehearsal. Neither blocks the demo.

## After January

1. Measure real sensor noise and drift, then integrate an ESP32 and a Raspberry Pi with the same event contract.
2. Validate MQTT delivery, reconnects and duplicate handling through AWS IoT Core before moving scoring to Lambda.
3. Validate each dog's baseline with carers before a pilot. Add authenticated access, owner permissions and background notifications before using real data.
4. Evaluate weekly reports and billing after pilot feedback.

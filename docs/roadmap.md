# January 2027 roadmap

**Target · Friday 29 January** — On a phone, a carer sees which dog needs attention, acknowledges one incident and watches the kennel recover. Run the whole sequence on a laptop with simulated readings.

[GitHub milestone](https://github.com/Flogrv/KennePulse/milestone/1) · [Architecture](architecture.md) · [Acceptance checklist](demo.md)

Dates are inclusive. Start #1 and #4 together. The simulator can write to a local log and the dashboard can use sample data until the API is ready.

[Project roadmap](https://github.com/users/Flogrv/projects/1/views/1) · [Board](https://github.com/users/Flogrv/projects/1/views/2) · [Delivery plan](https://github.com/users/Flogrv/projects/1/views/3) (project access required)

## 8 Jan · Show three kennels on a phone

| Dates | Task | Proposed lead | Needs | Evidence |
|---|---|---|---|---|
| 4–5 Jan | [#1 Set the sensor data format](https://github.com/Flogrv/KennePulse/issues/1) | Florian | — | Share the sample files and passing test output. |
| 4–5 Jan | [#4 Write the demo scenarios](https://github.com/Flogrv/KennePulse/issues/4) | Theo | — | Share the scenario table and expected results. |
| 6–8 Jan | [#2 Simulate three kennels](https://github.com/Flogrv/KennePulse/issues/2) | Mattis | #1 | Show a log with all three kennels and a pause affecting only Rex. |
| 6–8 Jan | [#3 Build the phone dashboard](https://github.com/Flogrv/KennePulse/issues/3) | Yanis | #1 | Attach phone screenshots of the normal and disconnected views. |

## 15 Jan · Show live data and explain a change

| Dates | Task | Proposed lead | Needs | Evidence |
|---|---|---|---|---|
| 11–13 Jan | [#5 Save and read sensor data](https://github.com/Flogrv/KennePulse/issues/5) | Florian | #1, #2 | Show the same history before and after restart and the result of a duplicate submission. |
| 11–13 Jan | [#6 Set the alert rules](https://github.com/Flogrv/KennePulse/issues/6) | Gabriel | #1, #4 | Share tests for noise, heat, recovery and missing data. |
| 14–15 Jan | [#7 Show live readings and history](https://github.com/Flogrv/KennePulse/issues/7) | Yanis + Florian | #3, #5, #6 | Show Rex changing state while the other two dogs remain Calm. |

## 22 Jan · Acknowledge one alert and reload the page

| Dates | Task | Proposed lead | Needs | Evidence |
|---|---|---|---|---|
| 18–20 Jan | [#8 Save one incident per alert](https://github.com/Flogrv/KennePulse/issues/8) | Gabriel + Florian | #5, #6 | Show a test covering repeated noise, a retry, a pause, recovery and a second incident. |
| 21–22 Jan | [#9 Acknowledge alerts on the phone](https://github.com/Flogrv/KennePulse/issues/9) | Yanis | #7, #8 | Record a phone walkthrough from Alert to acknowledgement and recovery. |

## 29 Jan · Run the full demo twice

| Dates | Task | Proposed lead | Needs | Evidence |
|---|---|---|---|---|
| 25–29 Jan | [#10 Test and record the demo](https://github.com/Flogrv/KennePulse/issues/10) | Theo + team | #2, #7, #9 | Attach the run notes, both test results and the video link. |

**25–26 Jan** — Install from a clean checkout and run the [checklist](demo.md). **27–28 Jan** — Fix failures and repeat until two runs pass. **29 Jan** — Present the tested version and the two-minute recording labelled Simulation.

## Optional work

| Dates | Task | Proposed lead | Needs | Evidence |
|---|---|---|---|---|
| 28–29 Jan | [#11 Show one dog to its owner](https://github.com/Flogrv/KennePulse/issues/11) | Yanis | #9 | Show the owner screen and its response for Rex. |
| 28–29 Jan | [#12 Send readings over MQTT](https://github.com/Flogrv/KennePulse/issues/12) | Florian + Mattis | #5, #8 | Share the two matching test logs. |

## Working agreement

Start with #1 and #4 in parallel. Use the same sample readings for the simulator, scoring tests and UI. Each issue closes after review with a test result or screenshot demonstrating its acceptance criteria. GitHub issues carry current status. The dates above are targets.

Reserve the final week for integration fixes and rehearsal. Only attempt #11 or #12 after the first successful full rehearsal. Neither blocks the demo.

## After January

1. Measure real sensor noise and drift, then integrate an ESP32 and a Raspberry Pi with the same event contract.
2. Validate MQTT delivery, reconnects and duplicate handling through AWS IoT Core before moving scoring to Lambda.
3. Validate each dog's baseline with carers before a pilot. Add authenticated access, owner permissions and background notifications before using real data.
4. Evaluate weekly reports and billing after pilot feedback.

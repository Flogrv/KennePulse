# Technical follow-up · January 2027

**Can a carer identify and acknowledge one noisy kennel from a phone?** By 29 January, demonstrate the full sequence with three simulated kennels and no cloud or hardware dependency.

## Delivery plan

```mermaid
gantt
    title KennelPulse · January 2027
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    section Inputs
    Contract and fixtures       :crit, a, 2027-01-04, 2d
    Simulation and UI fixtures  :b, 2027-01-06, 3d
    section Integration
    Ingestion and scoring       :crit, c, 2027-01-11, 3d
    Live dashboard and history  :crit, d, 2027-01-14, 2d
    Live status review          :milestone, m, 2027-01-15, 0d
    section Response
    Incident lifecycle          :crit, e, 2027-01-18, 3d
    Mobile acknowledgement      :crit, f, 2027-01-21, 2d
    section Release
    Integration tests and fixes :g, 2027-01-25, 4d
    Simulated demo              :milestone, h, 2027-01-29, 0d
```

| Review | Evidence to show |
|---|---|
| 8 Jan | Three independent streams and a phone layout using the same sample data |
| 15 Jan | Change noise in kennel 12 and inspect the resulting status and history |
| 22 Jan | Acknowledge one alert, reload the page and verify it stays acknowledged |
| 29 Jan | Repeat the [acceptance run](demo.md) twice from a clean start |

## Decisions for the review

- Confirm the simulated demo is acceptable for January. The original video script requires a later recording with real hardware.
- Agree on the [event format and scoring rules](architecture.md) before splitting frontend, simulator and backend work.
- If live integration slips past 15 January, drop both stretch goals and show history as a simple list. Protect incident handling and stale-data tests.

[Open the issue breakdown](roadmap.md) · [Track current progress on GitHub](https://github.com/Flogrv/KennePulse/milestone/1)

# Technical follow-up · January 2027

**Can a carer identify and acknowledge one noisy kennel from a phone?** By 29 January, demonstrate the full sequence with three simulated kennels and no cloud or hardware dependency.

[Software requirements](requirements.md) · [PDF](https://github.com/Flogrv/KennePulse/blob/main/deliverables/KennelPulse_CDC_January_2027.pdf) · [Detailed schedule](roadmap.md)

## Delivery plan

```mermaid
gantt
    title KennelPulse · January 2027
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    section Preparation
    1 · Set the sensor data format      :a, 2027-01-04, 2d
    4 · Write the demo scenarios        :b, 2027-01-04, 2d
    2 · Simulate three kennels          :c, 2027-01-06, 3d
    3 · Build the phone dashboard       :d, 2027-01-06, 3d
    section Live data
    5 · Save and read sensor data       :e, 2027-01-11, 3d
    6 · Set the alert rules             :f, 2027-01-11, 3d
    7 · Show live readings and history  :g, 2027-01-14, 2d
    section Alerts
    8 · Save one incident per alert     :h, 2027-01-18, 3d
    9 · Acknowledge alerts on the phone :i, 2027-01-21, 2d
    section Demo
    10 · Test and record the demo       :j, 2027-01-25, 5d
    Presentation                        :milestone, k, 2027-01-29, 0d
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

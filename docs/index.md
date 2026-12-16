# Technical follow-up · January 2027

**Can a carer spot Rex’s alert and acknowledge it in React Native?** By 29 January, demonstrate the full sequence with three kennels simulated in Node-RED.

[Software requirements](requirements.md) · [PDF](https://github.com/Flogrv/KennePulse/blob/main/deliverables/KennelPulse_CDC_January_2027.pdf) · [Detailed schedule](roadmap.md)

## Delivery plan

```mermaid
gantt
    title KennelPulse · January 2027
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    section Preparation
    1 · Define the sensor JSON format  :a, 2027-01-04, 2d
    4 · Write the Node-RED demo sequence  :b, 2027-01-04, 2d
    2 · Simulate 3 kennels in Node-RED  :c, 2027-01-06, 3d
    3 · Build the React Native dashboard  :d, 2027-01-06, 3d
    section Live data
    5 · Save and read kennel data  :e, 2027-01-11, 3d
    6 · Calculate Calm, Watch and Alert  :f, 2027-01-11, 3d
    7 · Show live data and dog history  :g, 2027-01-14, 2d
    section Alerts
    8 · Save one incident per alert  :h, 2027-01-18, 3d
    9 · Acknowledge alerts in React Native  :i, 2027-01-21, 2d
    section Demo
    10 · Record the Node-RED and app demo  :j, 2027-01-25, 5d
    Presentation                        :milestone, k, 2027-01-29, 0d
```

| Review | Evidence to show |
|---|---|
| 8 Jan | Node-RED Debug output and three React Native cards with sample data |
| 15 Jan | Change noise in kennel 12 and inspect the resulting status and history |
| 22 Jan | Acknowledge one alert, reopen the app and verify the saved time |
| 29 Jan | Repeat the [acceptance run](demo.md) twice from a clean start |

## Decisions for the review

- Confirm the simulated demo is acceptable for January. The original video script requires a later recording with real hardware.
- Agree on the [event format and scoring rules](architecture.md) before splitting frontend, simulator and backend work.
- If live integration slips past 15 January, drop both stretch goals and show history as a simple list. Protect incident handling and stale-data tests.

[Open the issue breakdown](roadmap.md) · [Track current progress on GitHub](https://github.com/Flogrv/KennePulse/milestone/1)

# Technical follow-up · January 2027

**Can a carer spot Rex’s alert and acknowledge it in React Native?** By 21 January, demonstrate the full sequence with three kennels simulated in Node-RED.

[Software requirements](requirements.md) · [PDF](https://github.com/Flogrv/KennePulse/blob/main/deliverables/KennelPulse_CDC_January_2027.pdf) · [Detailed schedule](roadmap.md)

## Delivery plan

```mermaid
gantt
    title KennelPulse · January 2027
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    section Preparation
    1 · Define the sensor JSON format  :a, 2027-01-04, 1d
    4 · Write the Node-RED demo sequence  :b, 2027-01-04, 1d
    section Build in parallel
    2 · Simulate 3 kennels in Node-RED  :c, 2027-01-05, 4d
    3 · Build the React Native dashboard  :d, 2027-01-05, 4d
    5 · Save and read kennel data  :e, 2027-01-05, 4d
    6 · Calculate Calm, Watch and Alert  :f, 2027-01-05, 4d
    section Integration
    7 · Show live data and dog history  :g, 2027-01-11, 3d
    8 · Save one incident per alert  :h, 2027-01-11, 3d
    9 · Acknowledge alerts in React Native  :i, 2027-01-14, 2d
    section Delivery
    10 · Record the Node-RED and app demo  :j, 2027-01-18, 4d
    Presentation and submission  :milestone, k, 2027-01-21, 0d
```

| Date | What to show |
|---|---|
| 4 Jan | One shared JSON example and the eight steps for Rex. |
| 8 Jan | Node-RED emits 65 readings. The API stores sample data, the rules pass their tests and the phone shows three sample cards. |
| 13 Jan | Live readings reach the phone. Open Rex’s history and verify that the API saves a single incident. |
| 15 Jan | Run the complete demo on a phone. Acknowledge the noise alert, reopen the app and check the saved time. Freeze features. |
| 18 Jan | Rehearse on the presentation network and fix any issues. |
| 19 Jan | Complete two runs with fresh databases and save both [run sheets](demo.md). |
| 20 Jan | Record the two-minute video labelled Simulation. Check playback and package the tested code and instructions. |
| **21 Jan** | **Present the demo and submit the recording, code and run sheets.** |

## Scope for the review

- Confirm the simulated demo is acceptable for 21 January. The original video script requires a later recording with real hardware.
- Use the [shared reading format](architecture.md) so Node-RED, React Native and the API can progress in parallel.
- Keep the owner preview and MQTT comparison in the backlog until after delivery.

[Open the issue breakdown](roadmap.md) · [Track current progress on GitHub](https://github.com/Flogrv/KennePulse/milestone/1)

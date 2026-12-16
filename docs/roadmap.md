# January 2027 roadmap

**Thursday 21 January 2027** · Run the Node-RED simulation on a laptop. Use a React Native phone app to identify Rex, check his history and acknowledge the alert.

[Roadmap](https://github.com/users/Flogrv/projects/1/views/1) · [Board](https://github.com/users/Flogrv/projects/1/views/2) · [Delivery plan](https://github.com/users/Flogrv/projects/1/views/3) · [Public milestone](https://github.com/Flogrv/KennePulse/milestone/1)

## Core tasks

On 4 January, agree on the JSON example and the demo timeline. Florian can build the API with the sample JSON while Mattis checks the Node-RED flow. Yanis and Mattis then connect the app to live data while Gabriel and Florian handle incidents.

| Dates | Task | Proposed lead | Needs |
|---|---|---|---|
| 4 Jan | [#1 Define the sensor JSON format](https://github.com/Flogrv/KennePulse/issues/1) | Florian | — |
| 4 Jan | [#4 Write the Node-RED demo sequence](https://github.com/Flogrv/KennePulse/issues/4) | Theo | — |
| 5–8 Jan | [#2 Simulate 3 kennels in Node-RED](https://github.com/Flogrv/KennePulse/issues/2) | Mattis | #1, #4 |
| 5–8 Jan | [#3 Build the React Native dashboard](https://github.com/Flogrv/KennePulse/issues/3) | Yanis | #1 |
| 5–8 Jan | [#5 Save and read kennel data](https://github.com/Flogrv/KennePulse/issues/5) | Florian | #1 |
| 5–8 Jan | [#6 Calculate Calm, Watch and Alert](https://github.com/Flogrv/KennePulse/issues/6) | Gabriel | #1, #4 |
| 11–13 Jan | [#7 Show live data and dog history](https://github.com/Flogrv/KennePulse/issues/7) | Yanis + Mattis | #2, #3, #5, #6 |
| 11–13 Jan | [#8 Save one incident per alert](https://github.com/Flogrv/KennePulse/issues/8) | Gabriel + Florian | #5, #6 |
| 14–15 Jan | [#9 Acknowledge alerts in React Native](https://github.com/Flogrv/KennePulse/issues/9) | Yanis | #7, #8 |
| 18–21 Jan | [#10 Record the Node-RED and app demo](https://github.com/Flogrv/KennePulse/issues/10) | Theo + team | #2, #7, #9 |

## Checkpoints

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

## Backlog after delivery

The owner preview and MQTT comparison have no scheduled dates. Neither is required for 21 January.

| Dates | Task | Proposed lead | Needs |
|---|---|---|---|
| Backlog | [#11 Show Rex to his owner](https://github.com/Flogrv/KennePulse/issues/11) | Yanis | #7 |
| Backlog | [#12 Compare MQTT and HTTP readings](https://github.com/Flogrv/KennePulse/issues/12) | Florian + Mattis | #5, #8 |

## After January

Replace the simulated measurements with ESP32 readings sent through the Raspberry Pi. Calibrate sensors on site before interpreting noise levels. Keep the same JSON fields, API and React Native screens.

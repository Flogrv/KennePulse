# January 2027 roadmap

**29 January** · Run the Node-RED simulation on a laptop. Use a React Native phone app to identify Rex, check his history and acknowledge the alert.

[Roadmap](https://github.com/users/Flogrv/projects/1/views/1) · [Board](https://github.com/users/Flogrv/projects/1/views/2) · [Delivery plan](https://github.com/users/Flogrv/projects/1/views/3) · [Public milestone](https://github.com/Flogrv/KennePulse/milestone/1)

## Core tasks

| Dates | Task | Proposed lead | Needs |
|---|---|---|---|
| 4–5 Jan | [#1 Define the sensor JSON format](https://github.com/Flogrv/KennePulse/issues/1) | Florian | — |
| 4–5 Jan | [#4 Write the Node-RED demo sequence](https://github.com/Flogrv/KennePulse/issues/4) | Theo | — |
| 6–8 Jan | [#2 Simulate 3 kennels in Node-RED](https://github.com/Flogrv/KennePulse/issues/2) | Mattis | #1, #4 |
| 6–8 Jan | [#3 Build the React Native dashboard](https://github.com/Flogrv/KennePulse/issues/3) | Yanis | #1 |
| 11–13 Jan | [#5 Save and read kennel data](https://github.com/Flogrv/KennePulse/issues/5) | Florian | #1, #2 |
| 11–13 Jan | [#6 Calculate Calm, Watch and Alert](https://github.com/Flogrv/KennePulse/issues/6) | Gabriel | #1, #4 |
| 14–15 Jan | [#7 Show live data and dog history](https://github.com/Flogrv/KennePulse/issues/7) | Yanis + Florian | #3, #5, #6 |
| 18–20 Jan | [#8 Save one incident per alert](https://github.com/Flogrv/KennePulse/issues/8) | Gabriel + Florian | #5, #6 |
| 21–22 Jan | [#9 Acknowledge alerts in React Native](https://github.com/Flogrv/KennePulse/issues/9) | Yanis | #7, #8 |
| 25–29 Jan | [#10 Record the Node-RED and app demo](https://github.com/Flogrv/KennePulse/issues/10) | Theo + team | #2, #7, #9 |

## Friday reviews

| Date | What to show |
|---|---|
| 8 Jan | Run Node-RED in Debug. Show 3 cards in React Native using sample data. Test the phone and laptop on the same network. |
| 15 Jan | Send the readings to the API. Watch Rex change status on the phone and open his history. |
| 22 Jan | Acknowledge one alert, reopen the app and see the saved time. |
| 29 Jan | Present the 2-minute recording labelled Simulation and both completed [run sheets](demo.md). |

## Optional after a successful rehearsal

| Dates | Task | Proposed lead | Needs |
|---|---|---|---|
| 28–29 Jan | [#11 Show Rex to his owner](https://github.com/Flogrv/KennePulse/issues/11) | Yanis | #7 |
| 28–29 Jan | [#12 Compare MQTT and HTTP readings](https://github.com/Flogrv/KennePulse/issues/12) | Florian + Mattis | #5, #8 |

## After January

Replace the simulated measurements with ESP32 readings sent through the Raspberry Pi. Calibrate sensors on site before interpreting noise levels. Keep the same JSON fields, API and React Native screens.

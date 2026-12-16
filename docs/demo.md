# Node-RED and React Native demo

Run the Node-RED flow and local API on the laptop. Select a fresh SQLite file for each run. Open the React Native app on a phone on the same private network. Keep the app in the foreground.

Before the first reading, check that the app shows Pending. After each run, restart the API with the same SQLite file and confirm the three histories still contain 23, 19 and 23 readings.

## Eight steps

Start at 0 seconds. Node-RED sends one JSON object per active kennel every 5 seconds. The phone refreshes every 3 seconds. Luna (11) stays at 45 dB and Milo (13) at 55 dB. All readings use 22 °C and no movement unless shown otherwise.

| Action | Data for Rex (12) | Result on the next refresh |
|---|---|---|
| 1. Start the flow | 0 and 5 s · 50 dB | All three dogs are Calm. |
| 2. Play one spike | 10 s · 70 dB, then 15 and 20 s · 50 dB | Rex stays Calm. |
| 3. Sustain the noise | 25, 30, 35 and 40 s · 70 dB | Watch at 30 s, Alert at 40 s for noise. |
| 4. Tap Acknowledge | 45 and 50 s · 70 dB | The saved time replaces the button. The incident stays open. |
| 5. Pause only Rex | No sample at 55, 60, 65 or 70 s | At 65 s Rex shows Stale over Alert. The other dogs are current. |
| 6. Resume after a 25 s gap | 75 and 80 s · 50 dB | Fresh at 75 s, Calm at 80 s. The first incident closes. |
| 7. Raise the temperature | 85, 90, 95 and 100 s · 31 °C, 50 dB | Watch at 90 s, Alert at 100 s. A new incident opens for heat. |
| 8. Restore normal temperature | 105 and 110 s · 22 °C, 50 dB | All three dogs are Calm. Both incidents are closed. |

## Run sheet

Rehearse on 18 January. Save both runs on 19 January, record the video on 20 January and present the tested version on Thursday 21 January 2027.

Expect 65 accepted readings per run. Luna and Milo each send 23 and Rex sends 19. Record the flow in Node-RED and the phone screen together. Label the recording **Simulation**.

| Run | Date and tester | Commit | Readings | Two resolved incidents | Recording |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |

The [Python replay](https://github.com/Flogrv/KennePulse/blob/main/kennelpulse/demo.py) is a reference for the sample sequence and rules. The January presentation uses Node-RED and React Native.

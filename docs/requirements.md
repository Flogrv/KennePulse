# KennelPulse · Software requirements

January 2027 · Technical follow-up · Epitech Barcelona · TEK04

## What the carer needs

A carer looking after several kennels needs to know which dog to check first. On 21 January, Node-RED will simulate three kennels and a carer will follow them in a React Native app.

### The demonstration

Rex is in kennel 12. The sound level rises while the two other kennels stay quiet. The carer sees why Rex needs attention, acknowledges the alert and watches the readings return to normal. The incident stays open until two normal readings arrive.

### People and scope

| Role | What they can do |
|---|---|
| Carer | Read all three kennels, inspect one history and acknowledge an incident. |
| Demo operator | Start the Node-RED flow and follow the readings in Debug. |
| Reviewer | Replay the same inputs and compare the results with the acceptance tests. |

### January scope

Node-RED and the local API run on a laptop. The phone connects over a private network and opens the kennel list directly. All dogs and readings are fictional. Physical sensors, AWS and real animal trials come later.

## What the software must do

The carer keeps the React Native app open. Node-RED supplies the readings for the entire demonstration.

| ID | Requirement | Acceptance check |
|---|---|---|
| R1 | Simulate three kennels | Node-RED sends temperature, noise and motion every 5 seconds. One run sends 23 readings for Luna, 19 for Rex and 23 for Milo. |
| R2 | Show the current readings | Each card shows the dog, kennel, status in words, readings and update time. The list refreshes every 3 seconds. |
| R3 | Keep a short history | Tap a card to see up to 60 readings for that dog. Keep them in time order across a service restart. |
| R4 | Explain each warning | Show Calm, Watch or Alert and identify noise or heat as the cause. A single spike cannot open an incident. |
| R5 | Acknowledge an alert | Show one incident with its opening time. Tap Acknowledge. The first saved time remains visible after reopening the app. |
| R6 | Show missing data | After 15 seconds without readings, show Stale above the previous status. Keep any open incident visible. |

### Example on the phone

**Kennel 12 · Rex · Alert**<br>
Noise 70 dB · Temperature 22 °C · No movement<br>
Opened 10:00:40 UTC · Acknowledge

Once the carer taps Acknowledge, the saved time replaces the button. The alert stays on screen until two normal readings arrive. The phone receives no background push notification.

### Coverage

R1 covers issues #1, #2 and #4. R2 and R3 cover #3, #5 and #7. R4 covers #6. R5 covers #8 and #9. R6 covers #6, #7 and #8. Issue #10 verifies all six requirements.

## How readings become alerts

Node-RED sends JSON to a local HTTP API. The API applies the Python rules and stores readings and incidents in SQLite. React Native displays the results.

### Test data

| Kennel | Dog | Usual noise | Noise flag starts at |
|---|---|---|---|
| 11 | Luna | 45 dB | 60 dB |
| 12 | Rex | 50 dB | 65 dB |
| 13 | Milo | 55 dB | 70 dB |

A reading counts as abnormal when noise reaches 15 dB above the dog's reference or temperature reaches 30 °C. Motion is displayed only. These values are invented for testing and have no clinical validation.

### Decision rules

| Input | Expected behaviour |
|---|---|
| No reading yet | Show Pending. Start at Calm with the first normal reading. |
| Two consecutive abnormal readings | Show Watch and the reason. |
| Four consecutive abnormal readings | Show Alert. Open one incident and keep its ID while the alert continues. |
| Two consecutive normal readings | Return to Calm and close any open incident. A new alert gets a new ID. |
| No data received for 15 seconds | Show Stale over the last state. Reset the counters and preserve any open incident. |
| Carer taps Acknowledge | Save the time once. Only two normal readings close the incident. |

### Data quality and privacy

Order readings by measurement time. Use server reception time to determine freshness. Store sound levels only, with no audio, owner details or real animal data.

## January delivery plan

Complete the phone demo by 15 January. Reserve 18–20 January for rehearsal and recording. The deadline is Thursday 21 January 2027.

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

### Final rehearsal and delivery

**18 Jan** · Rehearse on the presentation network and fix any issues.<br>
**19 Jan** · Run the eight steps twice with fresh databases. Save both run sheets.<br>
**20 Jan** · Record the two-minute simulation and check the submission files.<br>
**21 Jan** · Present the demo and submit the code, recording and run sheets.

### Backlog after delivery

| Dates | Task | Proposed lead | Needs |
|---|---|---|---|
| Backlog | [#11 Show Rex to his owner](https://github.com/Flogrv/KennePulse/issues/11) | Yanis | #7 |
| Backlog | [#12 Compare MQTT and HTTP readings](https://github.com/Flogrv/KennePulse/issues/12) | Florian + Mattis | #5, #8 |

## Acceptance test

Start the Node-RED flow with all three dogs at 22 °C. Only Rex changes. Each step uses the same 5-second clock. Check results on the next app refresh.

| Step | Action in kennel 12 | Pass condition |
|---|---|---|
| 01 | Send two normal readings. | All three cards show Calm with current data. |
| 02 | Send 70 dB once, then 50 dB twice. | No incident opens. |
| 03 | Send 70 dB four times. | Watch on reading 2. Alert on reading 4 with noise as the reason. |
| 04 | Tap Acknowledge. Send two more high readings. | One incident remains with the same ID and acknowledgement time. |
| 05 | Pause Rex for 25 seconds. | Rex shows Stale. His incident stays open. Luna and Milo stay current. |
| 06 | Resume at 50 dB twice. | The first reading clears Stale. The second restores Calm and closes the incident. |
| 07 | Send 31 °C and 50 dB four times. | A different incident opens for heat. |
| 08 | Return to 22 °C and 50 dB twice. | All three kennels show Calm. No open incidents remain. |

### Release decision

Run all eight steps twice from fresh databases. Record the commit, date and tester. Each run must produce 65 readings and two resolved incidents for Rex. Luna and Milo stay Calm throughout.

### What the reviewer receives

The code, Node-RED flow, setup instructions, both run sheets and a two-minute recording showing the flow and React Native app. The original video script still requires separate footage of a working physical prototype.

# KennelPulse · Software requirements

January 2027 · Technical follow-up · Epitech Barcelona · TEK04

## What the carer needs

A carer looking after several kennels needs to know which dog to check first. On 29 January, the team will demonstrate that decision on a phone using three simulated kennels.

### The demonstration

Rex is in kennel 12. The sound level rises while the two other kennels stay quiet. The carer sees why Rex needs attention, acknowledges the alert and watches the readings return to normal. The same incident stays visible throughout.

### People and scope

| Role | What they can do |
|---|---|
| Carer | Read all three kennels, inspect one history and acknowledge an incident. |
| Demo operator | Start, pause and reset the simulation. Change one kennel at a time. |
| Reviewer | Replay the same inputs and compare the results with the acceptance tests. |

### January scope

The team will run the demo on a laptop and a phone over a private network. All data is fictional. A single-dog owner preview and a local MQTT test are optional. Physical sensors, AWS deployment, background notifications and real animal trials come later.

## What the software must do

The carer keeps the web page open on a phone. Each check below must pass using simulated data.

| ID | Requirement | Acceptance check |
|---|---|---|
| R1 | Simulate three kennels | Send temperature, noise and motion every 5 seconds. Changing kennel 12 leaves 11 and 13 running normally. |
| R2 | Show the current readings | Each card shows the dog, kennel, status in words, readings and update time. At 375 px wide the page fits without sideways scrolling. |
| R3 | Keep a short history | Show the latest 60 readings per kennel, or all available if fewer. Keep them in time order across a service restart. |
| R4 | Explain each warning | Show Calm, Watch or Alert and identify noise or heat as the cause. A single spike cannot open an incident. |
| R5 | Acknowledge an alert | Show one incident with its opening time. Save the first acknowledgement time, keep it after reload and allow a retry if saving fails. |
| R6 | Show missing data | Separate a silent kennel from an unreachable server. A gap cannot resolve an incident or make a dog appear Calm. |

### Example on the phone

**Kennel 12 · Rex · Alert**<br>
Noise 70 dB · Temperature 22 °C · No movement<br>
Opened 10:00:15 UTC · Acknowledge

Once the carer taps Acknowledge, the saved time replaces the button. The alert stays on screen until two normal readings arrive. The phone receives no background push notification.

### Coverage

R1 covers issues #1, #2 and #4. R2 and R3 cover #3, #5 and #7. R4 covers #6. R5 covers #8 and #9. R6 covers #6, #7 and #8. Issue #10 verifies all six requirements.

## How readings become alerts

A simulator and a small web service run on one laptop. The service stores readings and incidents in SQLite. The phone requests an update every 3 seconds over the same private network.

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
| No accepted data for 15 seconds | Show Stale over the last state. Reset the counters and preserve any open incident. |
| Phone cannot reach the service | Show Disconnected across the page. Resume updates when the service returns. |

### Data quality and privacy

Reject invalid readings. Ignore duplicates and older timestamps without resetting the 15-second timer. Record sound level only. Keep the demo on the private network with no recordings, owner details or real animal data.

## January delivery plan

Dates are inclusive. The proposed leads can work in parallel where the Needs column shows a dash or the required tasks are complete.

| Dates | Task | Proposed lead | Needs |
|---|---|---|---|
| 4–5 Jan | [#1 Set the sensor data format](https://github.com/Flogrv/KennePulse/issues/1) | Florian | — |
| 4–5 Jan | [#4 Write the demo scenarios](https://github.com/Flogrv/KennePulse/issues/4) | Theo | — |
| 6–8 Jan | [#2 Simulate three kennels](https://github.com/Flogrv/KennePulse/issues/2) | Mattis | #1 |
| 6–8 Jan | [#3 Build the phone dashboard](https://github.com/Flogrv/KennePulse/issues/3) | Yanis | #1 |
| 11–13 Jan | [#5 Save and read sensor data](https://github.com/Flogrv/KennePulse/issues/5) | Florian | #1, #2 |
| 11–13 Jan | [#6 Set the alert rules](https://github.com/Flogrv/KennePulse/issues/6) | Gabriel | #1, #4 |
| 14–15 Jan | [#7 Show live readings and history](https://github.com/Flogrv/KennePulse/issues/7) | Yanis + Florian | #3, #5, #6 |
| 18–20 Jan | [#8 Save one incident per alert](https://github.com/Flogrv/KennePulse/issues/8) | Gabriel + Florian | #5, #6 |
| 21–22 Jan | [#9 Acknowledge alerts on the phone](https://github.com/Flogrv/KennePulse/issues/9) | Yanis | #7, #8 |
| 25–29 Jan | [#10 Test and record the demo](https://github.com/Flogrv/KennePulse/issues/10) | Theo + team | #2, #7, #9 |

### Final rehearsal

**25–26 Jan** · Start from a clean checkout. Run the checklist on a laptop and phone.<br>
**27–28 Jan** · Fix failures and repeat the tests until two full runs pass.<br>
**29 Jan** · Present the demo and hand over a two-minute recording labelled Simulation.

### Optional work

| Dates | Task | Proposed lead | Needs |
|---|---|---|---|
| 28–29 Jan | [#11 Show one dog to its owner](https://github.com/Flogrv/KennePulse/issues/11) | Yanis | #9 |
| 28–29 Jan | [#12 Send readings over MQTT](https://github.com/Flogrv/KennePulse/issues/12) | Florian + Mattis | #5, #8 |

Only start optional work after the first successful rehearsal. If the live dashboard slips past 15 January, drop both extras and keep a plain history list.

## Acceptance test

Start with the three kennels at 22 °C and their usual noise levels. Keep Luna and Milo quiet. Change Rex only, one reading every 5 seconds. Wait for the next phone refresh before checking each result.

| Step | Action in kennel 12 | Pass condition |
|---|---|---|
| 01 | Send two normal readings. | All three cards show Calm with current data. |
| 02 | Send 70 dB once, then 50 dB twice. | No incident opens. |
| 03 | Send 70 dB four times. | Watch on reading 2. Alert on reading 4 with noise as the reason. |
| 04 | Acknowledge, reload and send two more high readings. | One incident remains with the same ID and acknowledgement time. |
| 05 | Pause Rex for 16 seconds. | Rex shows Stale. His incident stays open. Luna and Milo stay current. |
| 06 | Resume at 50 dB twice. | The first reading clears Stale. The second restores Calm and closes the incident. |
| 07 | Send 31 °C and 50 dB four times. | A different incident opens for heat. |
| 08 | Return to 22 °C and 50 dB twice. | All three kennels show Calm. No open incidents remain. |

### Release decision

Run all eight steps twice from a reset. Record the commit, date, tester, results and any failure for each run. Include the phone screenshots, restart test and evidence that duplicate readings do not change the result. A failed core check blocks sign-off.

### What the reviewer receives

The tested code, setup and reset instructions, two passing test records and a two-minute simulation video. The original video script still requires separate footage of a working physical prototype.

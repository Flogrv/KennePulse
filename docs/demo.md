# January demo checklist

Manual acceptance checklist for the January software-simulated demo (no physical hardware). All checks are intended to be verified on a mobile web viewport.

## 1. Preconditions & Baseline
- [ ] Simulation runs in software-only mode with no physical sensor hardware connected.
- [ ] Mobile web view loads cleanly without horizontal overflow and displays **three kennels**.
- [ ] **Rex** is assigned to **Kennel 12** and clearly labeled on the kennel card and detail view.
- [ ] All three kennels start in the **Calm** state with fresh simulated telemetry.

## 2. Sustained Noise Escalation (Calm → Watch → Alert)
- [ ] Brief noise spikes do not immediately trigger an Alert.
- [ ] Triggering sustained noise in **Kennel 12 (Rex)** transitions its status from **Calm** to **Watch**.
- [ ] Continuing sustained noise past the alert threshold escalates **Kennel 12 (Rex)** from **Watch** to **Alert**.

## 3. In-App Incident Lifecycle (Mobile Web)
- [ ] Escalating to **Alert** opens **one** in-app incident on mobile web for **Kennel 12 (Rex)** (no duplicate incidents created while noise remains sustained).
- [ ] Tapping **Acknowledge** on mobile web records the acknowledgement on that incident and prevents re-alerting for the same ongoing event.
- [ ] Returning noise to baseline triggers automatic recovery, resolving the incident and returning **Kennel 12 (Rex)** to **Calm**.

## 4. Stale Telemetry Handling
- [ ] Stopping simulated telemetry updates for a kennel marks its telemetry status as **Stale** (distinct from Calm, Watch, and Alert).
- [ ] Resuming simulated telemetry updates clears the **Stale** indicator and restores live status display.

## 5. Kennel Isolation
- [ ] Sustained noise, **Watch/Alert** escalation, **Acknowledge**, and recovery for **Kennel 12 (Rex)** do not alter the status or create incidents in the other two kennels.
- [ ] **Stale** telemetry in one kennel does not mark the remaining two kennels as stale.

## 6. Reproducible test sequence

Use [the demo rules](architecture.md) and wait for each dashboard refresh. Send samples five seconds apart. Keep kennels 11 and 13 quiet throughout.

| Rex in kennel 12 | Expected result |
|---|---|
| 22 °C, 50 dB twice | Calm |
| 70 dB once, then 50 dB twice | No incident |
| 70 dB four times | Watch on sample 2, Alert on sample 4 |
| Acknowledge, reload, send 70 dB twice | Same acknowledged incident |
| Pause for 16 seconds and wait for refresh | Stale, incident remains open |
| Resume at 50 dB twice | Fresh, Calm, incident resolved |
| 31 °C and 50 dB four times | New incident with heat as the reason |
| 22 °C and 50 dB twice | Calm again |

## 7. Test record

Reset the simulation before each run. Copy this table into [issue #10](https://github.com/Flogrv/KennePulse/issues/10). Attach evidence for each pass and repeat any failed run after a fix.

| Run | Date and tester | Commit | Steps 1–8 | Evidence and failures |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |

Also check that restarting the service preserves history, duplicate readings leave the last update time unchanged and a failed acknowledgement can be retried.

# Architecture · January prototype

**Proposed design.** One laptop runs Node-RED, the local Python HTTP API and SQLite. A phone on the same private network runs the React Native app. Use fictional dogs only. No audio, video or owner information enters the system.

```mermaid
flowchart LR
    S[Node-RED · 3 kennels] -->|HTTP JSON every 5 s| V
    subgraph Local service
        V[Validate and order] --> R[Score per dog]
        R --> I[Update incident]
        I --> D[(SQLite)]
        D --> Q[Read API]
        A[Acknowledge] --> D
    end
    Q -->|Poll every 3 s| W[React Native app]
    W -->|Incident ID| A
```

Node-RED runs the [110-second sequence](demo.md). Its Debug panel shows each outgoing event. The API calculates status and keeps history and acknowledgements in SQLite. React Native opens directly on the three cards, reads one history on tap and sends the selected incident ID when the carer taps Acknowledge. Alerts appear in the foreground.

## Event contract v1

```json
{"version":1,"kennelId":"12","observedAt":"2027-01-15T10:00:00Z","temperatureC":22.0,"noiseDb":50,"motion":false}
```

Node-RED sends one event per active kennel every five seconds. Require a known kennel (11, 12 or 13), UTC timestamp, finite numeric temperature and sound level, and boolean motion. The server maps each kennel to one fixed dog for this demo. Reject invalid payloads with HTTP 400. Ignore repeat or out-of-order timestamps per kennel without refreshing freshness. Store the reading, dog ID, score and incident changes in one transaction.

| Route | Responsibility |
|---|---|
| POST /api/v1/readings | Accept one event. Return 201 on insert or 200 for an ignored event |
| GET /api/v1/kennels | Latest reading, dog, state, reason, freshness and active incident per kennel |
| GET /api/v1/kennels/{kennelId}/history | Last 60 accepted readings and states, oldest first |
| POST /api/v1/incidents/{id}/ack | Preserve the first acknowledgement time on retry. Return 404 for an unknown ID |

### Example phone responses

Proposed `GET /api/v1/kennels` response during the noise test, before acknowledgement. Each entry has the same fields. Times use UTC.

```json
[
  {"kennelId":"11","dog":"Luna","status":"Calm","reason":null,"stale":false,"observedAt":"2027-01-15T10:00:40Z","receivedAt":"2027-01-15T10:00:40Z","temperatureC":22,"noiseDb":45,"motion":false,"incident":null},
  {"kennelId":"12","dog":"Rex","status":"Alert","reason":"noise","stale":false,"observedAt":"2027-01-15T10:00:40Z","receivedAt":"2027-01-15T10:00:40Z","temperatureC":22,"noiseDb":70,"motion":false,"incident":{"id":1,"openedAt":"2027-01-15T10:00:40Z","reason":"noise","acknowledgedAt":null}},
  {"kennelId":"13","dog":"Milo","status":"Calm","reason":null,"stale":false,"observedAt":"2027-01-15T10:00:40Z","receivedAt":"2027-01-15T10:00:40Z","temperatureC":22,"noiseDb":55,"motion":false,"incident":null}
]
```

Proposed `POST /api/v1/incidents/1/ack` response. A retry returns the saved timestamp. The next dashboard response includes this object in Rex's card.

```json
{"id":1,"openedAt":"2027-01-15T10:00:40Z","reason":"noise","acknowledgedAt":"2027-01-15T10:00:44Z"}
```

### Replay and restart

Use the sensor timestamp (`observedAt`) to order readings and reject duplicates per kennel. Use the server's acceptance time (`receivedAt`) for freshness. For tests, pass a simulated clock to the same rules. When both thresholds are met, display both causes and keep the original cause on the open incident.

In the planned service, save the latest state, counters, both timestamps and open incident atomically with the reading. Restore them on restart and recheck freshness before displaying the state. For a clean test run, start the demo with a new, empty SQLite file. Keep previous files for evidence. Restart with the same file to test recovery.

## Deterministic demo rules

These are synthetic test parameters. They have no clinical validation. Motion is displayed and recorded for later analysis.

- Set a fixed noise reference per fictional dog. Use 45 dB for Luna in kennel 11, 50 dB for Rex in 12 and 55 dB for Milo in 13. Flag noise at least 15 dB above reference or simulated temperature at least 30 °C. Record which condition triggered the flag.
- Start at Calm on a normal reading. Two consecutive flagged samples produce Watch and four produce Alert. Open one incident on entering Alert. Repeated flags keep the same incident.
- Acknowledgement records a staff action. It leaves the score unchanged. Two consecutive unflagged readings restore Calm and resolve any open incident. A new episode gets a new ID.
- Before first data show Pending. After 15 seconds without accepted data show Stale over the last known state, reset consecutive counters and keep any incident open. Resume counting with the next fresh reading.

## Hardware migration

```mermaid
flowchart LR
    E[ESP32 per kennel] --> P[Raspberry Pi gateway]
    P -->|MQTT over TLS| C[AWS IoT Core]
    C --> L[Lambda validation and scoring]
    L --> B[(Persistent storage)]
    B --> API[Authenticated API]
    API --> UI[Carer and owner views]
```

The gateway would publish v1 events on `sites/{siteId}/kennels/{kennelId}/readings`. Keep scoring independent of transport. Before migration, replay the same fixture through both paths and compare states and incident counts. Real deployments also need time-bound dog assignments, site isolation and calibrated sensors.

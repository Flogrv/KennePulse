# Architecture · January prototype

**Proposed design.** One laptop runs the simulator, web service and SQLite database. A phone on the same private network opens the web UI. Use fictional dogs only. No audio, video or owner information enters the system.

```mermaid
flowchart LR
    S[Three simulated kennels] -->|HTTP JSON every 5 s| V
    subgraph Local service
        V[Validate and order] --> R[Score per dog]
        R --> I[Update incident]
        I --> D[(SQLite)]
        D --> Q[Read API]
        A[Acknowledge] --> D
    end
    Q -->|Poll every 3 s| W[Carer web app]
    W -->|Incident ID| A
```

A single service keeps the demo reproducible. HTTP allows replay from a fixture. SQLite preserves readings and acknowledgements after restart. Polling bounds the extra display delay to one refresh interval under normal local conditions. Alerts appear only while the page is open.

## Event contract v1

```json
{"version":1,"kennelId":"12","observedAt":"2027-01-15T10:00:00Z","temperatureC":22.0,"noiseDb":52,"motion":false}
```

The simulator sends one event per kennel every five seconds. Require a known kennel (11, 12 or 13), UTC timestamp, finite numeric temperature and sound level, and boolean motion. The server maps each kennel to one fixed dog for this demo. Reject invalid payloads with HTTP 400. Ignore repeat or out-of-order timestamps per kennel without refreshing freshness. Store the reading, dog ID, score and incident changes in one transaction.

| Route | Responsibility |
|---|---|
| POST /api/v1/readings | Accept one event. Return 201 on insert or 200 for an ignored event |
| GET /api/v1/kennels | Latest reading, dog, state, reason, freshness and active incident per kennel |
| GET /api/v1/kennels/12/history | Last 60 accepted readings and states, oldest first |
| POST /api/v1/incidents/{id}/ack | Preserve the first acknowledgement time on retry. Return 404 for an unknown ID |

## Deterministic demo rules

These are synthetic test parameters. They have no clinical validation. Motion is displayed and recorded for later analysis.

- Set a fixed noise reference per fictional dog. Use 45 dB for Luna in kennel 11, 50 dB for Rex in 12 and 55 dB for Milo in 13. Flag noise at least 15 dB above reference or simulated temperature at least 30 °C. Record which condition triggered the flag.
- Start at Calm on a normal reading. Two consecutive flagged samples produce Watch and four produce Alert. Open one incident on entering Alert. Repeated flags keep the same incident.
- Acknowledgement records a staff action. It leaves the score unchanged. Two consecutive unflagged readings restore Calm and resolve any open incident. A new episode gets a new ID.
- Before first data show Pending. After 15 seconds without accepted data show Stale over the last known state, reset consecutive counters and keep any incident open. Resume counting with the next fresh reading. If polling fails, show Disconnected across the dashboard.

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

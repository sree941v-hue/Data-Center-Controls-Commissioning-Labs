# Data Center Controls & Commissioning Labs

An independent learning portfolio for a transition from software quality engineering to industrial controls commissioning. Everything in this repository is a **simulation or training exercise**. It does not represent work on live equipment, validated safety controls or commissioned facilities.

**Status:** Starter materials prepared; personal lab execution and evidence pending. Sample code and test plans are learning aids, not claims of completed work.

## Projects

| Lab | Goal | Execution status |
|---|---|---|
| [01 – PLC pump control](01-PLC-Pump-Control/) | CODESYS ladder logic, interlocks, fault response | Not yet run |
| [02 – Modbus TCP verification](02-Modbus-TCP-Verification/) | Signal mapping and communication checks | Not yet run |
| [03 – BMS monitoring](03-BMS-Monitoring/) | Simulated cooling status, alarms, trends | Not yet run |
| [04 – EPMS monitoring](04-EPMS-Monitoring/) | Simulated power meter and UPS data | Not yet run |
| [05 – Integrated commissioning](05-Integrated-Commissioning/) | L2-style review and L3–L5-style simulated tests | Not yet run |

## Architecture

```mermaid
flowchart LR
  A[CODESYS pump logic exercise] --> B[Concept comparison]
  C[Python simulated devices] --> D[Modbus TCP localhost:1502]
  D --> E[Modbus client]
  D --> F[Ignition SCADA]
  F --> G[BMS dashboard]
  F --> H[EPMS dashboard]
  E --> I[Test records]
  G --> I
  H --> I
```

The Python exercise supplies simulated points independently of CODESYS. Integration of an actual CODESYS runtime is an optional extension; do not claim it until tested.

## Tools
- [CODESYS Development System](https://us.store.codesys.com/codesys.html) (Windows)
- [QModMaster](https://github.com/elbarbas/QModMaster) (Modbus client)
- [Ignition Maker Edition](https://inductiveautomation.com/ignition/maker-edition)
- [Inductive University](https://inductiveuniversity.com/)
- Python 3 (standard library, no packages needed for the supplied simulator)

Keep everything on localhost. Never connect this training code to live equipment or a production network. Do not publish employer data, credentials or proprietary drawings.

## Evidence
For each completed lab: record the date, versions used, steps performed, actual results, defects and retest outcomes. Save your own screenshots. See [test records](Commissioning-Test-Records/).

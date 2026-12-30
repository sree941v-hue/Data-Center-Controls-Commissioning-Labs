# 02 – Modbus TCP point verification

**Status:** Personal execution pending.

## Setup
Install Python 3 and QModMaster. From this folder run:

```powershell
py -3 simulator.py
```

The simulation listens on 127.0.0.1 port 1502, unit 1. It is read-only over Modbus. Commands in the simulator console change the mock signals; no physical devices are controlled.

In QModMaster choose TCP, connect to localhost:1502, set unit ID 1, and read coils (function 01) starting at protocol offset 0, quantity 4. Read holding registers (function 03) starting at protocol offset 0, quantity 7. Some tools display one-based register references; check the address convention and compare against point-map.csv.

## Test
- Type `normal`, read coils and registers and record the observed values.
- Type `fault`, read run/alarm coils and compare with the map.
- Type `powerfail`, read UPS status and voltage/current.
- Stop the simulator with `quit`, check that the Modbus client reports a timeout/disconnect; restart and verify recovery.
- Screenshots and test log: save actual readings, connection settings and timestamp.

Optional extension: configure a separate CODESYS Control Win SoftPLC runtime and a Modbus TCP Server to map PLC variables. The IDE's ordinary simulation mode does not run fieldbus drivers. Do not use this Python simulator as proof of CODESYS Modbus integration.

No claim of actual field point-to-point checkout is made.

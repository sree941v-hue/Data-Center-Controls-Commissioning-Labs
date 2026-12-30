# 04 – Simulated EPMS dashboard

**Status:** Not yet configured or tested in Ignition.

Reuse the read-only local Modbus device from lab 02. Create tags for voltage, current, frequency, UPS on-battery status, UPS battery percentage and simulated power.

## Procedure
1. Apply scale factors from point-map.csv. Capture raw values and engineering-unit values.
2. Create a separate Perspective screen with numeric readings, power source/UPS status and alarms.
3. Configure a training-only low voltage alarm (e.g. below 450 V) and UPS on-battery indication. These mock thresholds and values are not a physical electrical design.
4. Enter normal; compare the dashboard readings against the point map.
5. Enter powerfail; confirm the simulated incoming voltage/current/frequency display zero, UPS on-battery flag activates, and battery value reads 95%. Verify alarm state and history/trend if configured.
6. Enter normal; verify restoration, record timestamps, and observe the alarm state and any required acknowledgement.
7. Document actual results, screenshots and any defects. Record only what was actually verified.

# 05 – Integrated commissioning-style exercise

**Status:** Execution pending.

## L2-style documentation review
Review sample point-map.csv against the mock data definitions and SCADA tag list. Check IDs, data types, scaling, units, and alarm definitions. This is a document review only; no panels, wiring or live devices were inspected.

## L3-style point verification
Compare each raw value in the Modbus client against the corresponding tag/dashboard value. Confirm expected scaling and quality.

## L4-style functional verification
Run pump logic tests in CODESYS; then independently run the simulated cooling/power dashboard tests. Observe sequences, alarm activation, trends (if configured), communication quality and reset/recovery.

## L5-style integrated scenario
With both BMS and EPMS dashboards open, switch the shared mock device from normal to powerfail. Check cooling status, UPS on-battery status, incoming voltage and alarm indicators. Capture actual results, then restore normal and retest. This exercises shared data behavior, not physical equipment interlocks or a facility IST.

Use the CSV test record and defect template under Commissioning-Test-Records. Do not mark Pass without evidence.

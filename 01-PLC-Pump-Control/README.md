# 01 – PLC pump control

**Status:** Not yet run in CODESYS.

## Objective
Implement a simulated motor/pump start and stop sequence. A stop or overload removes the run command; clearing a fault does not restart the pump if the start input remains held.

## Steps
1. Install CODESYS Development System on Windows. Create a standard project, select your installed target, and choose Ladder Diagram (LD) for PLC_PRG.
2. Declare BOOLs: Start_PB (FALSE), Stop_OK (TRUE), Overload (FALSE), Pump_Run (FALSE), Alarm_Active (FALSE). Add a rising-edge trigger instance (R_TRIG) for Start_PB. The supplied Structured Text is a reference for the intended logic.
3. In LD, call R_TRIG with Start_PB. Place Stop_OK and the inverted Overload contact in series with a parallel branch of rising-edge Q and Pump_Run; drive the Pump_Run coil. Use an Overload contact to drive Alarm_Active.
4. Use Online > Simulation, login and start. Toggle variables using write values; observe run and alarm outputs.
5. Test start, release, stop, overload, clearing a fault while start remains held, and a fresh start. Record actual results.
6. Save the CODESYS project and your screenshots once you have tested them.

This is example logic for a simulated non-safety-rated process, not a safety circuit or physical wiring design.

// Reference for simulation only; paste declaration and implementation
// into a CODESYS program in Structured Text, or translate to LD.
PROGRAM PLC_PRG
VAR
    Start_PB : BOOL := FALSE;
    Stop_OK : BOOL := TRUE;
    Overload : BOOL := FALSE;
    Pump_Run : BOOL := FALSE;
    Alarm_Active : BOOL := FALSE;
    StartEdge : R_TRIG;
END_VAR

StartEdge(CLK := Start_PB);
IF NOT Stop_OK OR Overload THEN
    Pump_Run := FALSE;
ELSIF StartEdge.Q THEN
    Pump_Run := TRUE;
END_IF;
Alarm_Active := Overload;

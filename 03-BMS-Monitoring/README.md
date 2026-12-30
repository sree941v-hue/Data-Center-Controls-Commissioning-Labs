# 03 – Simulated BMS dashboard

**Status:** Not yet configured or tested in Ignition.

## Steps
1. Download Ignition and start the Gateway on your Windows machine. Follow [Inductive University](https://inductiveuniversity.com/) introductory Gateway, OPC/device connectivity, tags and Perspective lessons.
2. Start lab 02's simulator. In the Gateway device connections configure a Modbus TCP device for 127.0.0.1:1502 and unit ID 1. Use your installed version's address syntax and verify against the point map with QModMaster.
3. Create OPC tags for fan status, pump status, pump alarm, temperature and humidity. Apply scaling (temperature and humidity x 0.1); verify raw vs scaled values.
4. Open Designer, make a Perspective dashboard with numeric displays, equipment state and alarm status. Set a training-only temperature high alarm at 30 C and a pump alarm on the mock fault bit.
5. Configure history/trend collection if available in your edition and setup; otherwise document a live trend or table of sampled values. These are illustrative training thresholds, not operating specifications.
6. Switch simulator between normal and fault. Confirm temperatures and fan/pump indicators change; verify alarm and trend response; return to normal.
7. Disconnect/reconnect the simulator; inspect quality/stale data behavior. Record actual observations, screenshots and any defects.

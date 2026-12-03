# SWYNEX Task 3 – Simulation or Scripted Automation
## Smart Warehouse Package Sorting Robot

### Objective
Demonstrate the package-sorting workflow using a Python script simulation.

### Workflow
1. Detect package.
2. Check system readiness.
3. Read destination label.
4. Select matching bin for NORTH, SOUTH, or EAST.
5. Route unknown labels to REJECT_BIN.
6. Verify routing and close the gate.
7. Demonstrate emergency stop and manual reset.

### Inputs
Package ID, destination label, emergency-stop signal, and system-ready signal.

### Outputs
Conveyor command (ON/OFF), sorter gate (destination/CLOSED), status messages, and simulated alarm state.

### Run
Use Python 3.9+:
`python warehouse_simulation.py`

No third-party packages are required.

### Why simulation?
A script makes the sequence and decision logic repeatable and testable without physical conveyor hardware.

### Safety scope
This is an educational software simulation only. It is not connected to real machinery and is not a certified industrial safety controller.

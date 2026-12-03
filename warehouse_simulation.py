"""SWYNEX Task 3: warehouse package sorting simulation. Educational demo only."""
DESTINATIONS = {"NORTH":"NORTH_BIN", "SOUTH":"SOUTH_BIN", "EAST":"EAST_BIN"}

class WarehouseSimulation:
    def __init__(self):
        self.stopped=False
        self.results=[]
    def process(self, package_id, label, emergency=False, system_ready=True):
        print(f"\\n--- {package_id}: {label} ---")
        if emergency:
            self.stopped=True
            print("SAFE STOP: conveyor=OFF, gate=CLOSED, alarm=ON")
            self.results.append((package_id,label,"STOPPED"))
            return
        if self.stopped:
            print("System held: operator reset required")
            self.results.append((package_id,label,"HELD"))
            return
        print("State: PACKAGE_DETECTED -> CHECK_SAFETY")
        if not system_ready:
            self.stopped=True
            print("SAFE STOP: system not ready; conveyor=OFF; gate=CLOSED; alarm=ON")
            self.results.append((package_id,label,"STOPPED"))
            return
        print("State: READ_LABEL -> SELECT_BIN")
        target=DESTINATIONS.get((label or "").strip().upper(),"REJECT_BIN")
        print(f"State: SORTING | conveyor=ON | gate={target}")
        print("State: VERIFY | conveyor=OFF | gate=CLOSED")
        print(f"Completed: {package_id} routed to {target}")
        self.results.append((package_id,label,target))
    def reset(self):
        self.stopped=False
        print("Operator reset accepted; system returned to IDLE")
    def summary(self):
        print("\\nSIMULATION SUMMARY")
        for row in self.results: print(" | ".join(row))
        print("Final outputs: conveyor=OFF | gate=CLOSED")

if __name__=="__main__":
    sim=WarehouseSimulation()
    for item in [("PKG-001","NORTH"),("PKG-002","SOUTH"),("PKG-003","EAST"),("PKG-004","UNKNOWN")]:
        sim.process(*item)
    sim.process("PKG-005","NORTH",emergency=True)
    sim.reset()
    sim.summary()

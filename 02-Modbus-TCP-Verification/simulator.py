"""Read-only, localhost-only educational Modbus TCP mock.
Supports FC01 (coils) and FC03 (holding registers); no real-device writes.
"""
import socketserver
import struct
import threading

SCENARIOS = {
    "normal": ([1, 0, 1, 0], [220, 450, 4800, 1250, 6000, 100, 800]),
    "fault": ([0, 1, 0, 0], [320, 450, 4800, 1250, 6000, 100, 800]),
    "powerfail": ([0, 0, 0, 1], [280, 450, 0, 0, 0, 95, 0]),
}
state = "normal"
lock = threading.Lock()

def response(pdu, scenario):
    if len(pdu) != 5:
        return bytes([(pdu[0] if pdu else 0) | 0x80, 3])
    fc, offset, count = struct.unpack(">BHH", pdu)
    if fc not in (1, 3):
        return bytes([fc | 0x80, 1])
    points = SCENARIOS[scenario][0 if fc == 1 else 1]
    if not 1 <= count <= (2000 if fc == 1 else 125):
        return bytes([fc | 0x80, 3])
    if offset + count > len(points):
        return bytes([fc | 0x80, 2])
    values = points[offset:offset+count]
    if fc == 1:
        packed = bytearray((count + 7) // 8)
        for i, value in enumerate(values):
            packed[i // 8] |= value << (i % 8)
    else:
        packed = struct.pack(">" + "H"*count, *values)
    return bytes([fc, len(packed)]) + packed

class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        while True:
            header = self.rfile.read(7)
            if len(header) != 7:
                return
            transaction, protocol, length, unit = struct.unpack(">HHHB", header)
            if protocol != 0 or not 2 <= length <= 254:
                return
            pdu = self.rfile.read(length - 1)
            if len(pdu) != length - 1:
                return
            if unit != 1:
                continue
            with lock:
                payload = response(pdu, state)
            self.wfile.write(struct.pack(">HHHB", transaction, 0, len(payload)+1, unit)+payload)
            self.wfile.flush()

class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

if __name__ == "__main__":
    with Server(("127.0.0.1", 1502), Handler) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        print("Local simulated Modbus TCP server: 127.0.0.1:1502, unit 1")
        try:
            while True:
                command = input("normal / fault / powerfail / quit > ").strip().lower()
                if command == "quit":
                    break
                if command in SCENARIOS:
                    with lock:
                        state = command
                    print("Scenario:", state)
                else:
                    print("Unknown command")
        except (EOFError, KeyboardInterrupt):
            pass
        finally:
            server.shutdown()

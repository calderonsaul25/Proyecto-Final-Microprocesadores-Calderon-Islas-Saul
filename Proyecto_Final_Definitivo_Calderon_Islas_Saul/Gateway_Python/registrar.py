#!/usr/bin/env python3
"""Recibe registros CSV del STM32 por FTDI y los guarda con fecha/hora."""
import argparse
import csv
from datetime import datetime
from pathlib import Path
import math

def parse_record(line):
    parts = line.strip().split(",")
    if len(parts) != 5:
        return None
    try:
        elapsed_ms = int(parts[0])
        humidity = float(parts[1])
        temperature = float(parts[2])
        v_humidity = float(parts[3])
        v_ntc = float(parts[4])
    except ValueError:
        return None
    if elapsed_ms < 0 or not all(math.isfinite(v) for v in (humidity, temperature, v_humidity, v_ntc)):
        return None
    if not (0 <= humidity <= 100 and -0.5 <= temperature <= 60.5 and 0 <= v_humidity <= 3.3 and 0 <= v_ntc <= 3.3):
        return None
    return elapsed_ms, humidity, temperature, v_humidity, v_ntc

def main():
    import serial
    parser = argparse.ArgumentParser(description="Registro ambiental AMT1001")
    parser.add_argument("--port", required=True, help="Ej. COM5 en Windows o /dev/ttyUSB0")
    parser.add_argument("--baud", type=int, default=9600)
    parser.add_argument("--output", default="mediciones_amt1001.csv")
    args = parser.parse_args()

    output = Path(args.output)
    new_file = not output.exists() or output.stat().st_size == 0
    print(f"Abriendo {args.port} a {args.baud} baudios. Ctrl+C para terminar.")
    try:
        with serial.Serial(args.port, args.baud, timeout=2) as ser, \
             output.open("a", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            if new_file:
                writer.writerow(["fecha_hora", "tiempo_ms", "humedad_pct",
                                 "temperatura_C", "voltaje_humedad_V", "voltaje_ntc_V"])
            while True:
                raw = ser.readline()
                if not raw:
                    continue
                line = raw.decode("ascii", errors="replace").strip()
                record = parse_record(line)
                if record is None:
                    if line and not line.startswith("#"):
                        print("Linea ignorada:", line)
                    continue
                timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
                writer.writerow([timestamp, *record])
                csvfile.flush()
                print(f"{timestamp} | HR={record[1]:.1f}% | T={record[2]:.1f} C")
    except KeyboardInterrupt:
        print("\nRegistro detenido por el usuario.")
    except serial.SerialException as exc:
        raise SystemExit(f"Error de puerto serie: {exc}")

if __name__ == "__main__":
    main()

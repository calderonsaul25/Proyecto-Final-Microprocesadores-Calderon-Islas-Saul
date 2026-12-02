#!/usr/bin/env python3
"""Grafica las mediciones guardadas por registrar.py."""
import argparse
import pandas as pd
import matplotlib.pyplot as plt

def main():
    parser = argparse.ArgumentParser(description="Graficas AMT1001")
    parser.add_argument("csv", nargs="?", default="mediciones_amt1001.csv")
    args = parser.parse_args()

    data = pd.read_csv(args.csv)
    if data.empty:
        raise SystemExit("El archivo CSV no contiene mediciones.")
    data["fecha_hora"] = pd.to_datetime(data["fecha_hora"])

    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.plot(data["fecha_hora"], data["temperatura_C"], marker=".", label="Temperatura (°C)")
    ax.set_xlabel("Fecha y hora")
    ax.set_ylabel("Temperatura (°C)")
    ax.grid(True)
    ax.legend()
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig("temperatura.png", dpi=160)

    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.plot(data["fecha_hora"], data["humedad_pct"], marker=".", label="Humedad relativa (%RH)")
    ax.set_xlabel("Fecha y hora")
    ax.set_ylabel("Humedad relativa (%RH)")
    ax.grid(True)
    ax.legend()
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig("humedad.png", dpi=160)
    plt.show()

if __name__ == "__main__":
    main()

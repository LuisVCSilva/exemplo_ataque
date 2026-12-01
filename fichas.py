"""Experimento fechado com cinco fichas e uma impressão numérica de brinquedo."""
import csv
from pathlib import Path

FICHAS = ("LUA", "MAR", "SOL", "RIO", "RAM")


def marca(ficha):
    return sum(map(ord, ficha)) % 17


def comparar():
    with Path(__file__).with_name("dump.csv").open(encoding="utf-8") as arquivo:
        for linha in csv.DictReader(arquivo):
            candidatas = [f for f in FICHAS if marca(f) == int(linha["marca"])]
            yield linha["conta"], linha["marca"], candidatas


if __name__ == "__main__":
    for conta, valor, candidatas in comparar():
        print(conta, valor, ", ".join(candidatas) or "sem correspondência")

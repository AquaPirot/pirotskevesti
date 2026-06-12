#!/usr/bin/env python3
"""Generiše PDF katalog iz katalog.html pomoću WeasyPrint-a.

Upotreba:
    pip install weasyprint
    python3 build.py
"""
import os
from weasyprint import HTML

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "katalog.html")
OUT = os.path.join(BASE, "Luxara-Pergole-Katalog.pdf")

HTML(filename=SRC, base_url=BASE).write_pdf(OUT)
print(f"Generisan: {OUT}")

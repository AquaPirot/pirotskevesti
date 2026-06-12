# Luxara — PDF katalog pergola

Premium prodajni katalog bioklimatskih pergola (Luxara / AG Group), 8 strana A4.

## Fajlovi
- `katalog.html` — izvor kataloga (sav sadržaj i dizajn, uključujući SVG ilustracije)
- `fonts/` — Montserrat + Cormorant Garamond (Google Fonts, OFL licenca)
- `build.py` — generiše PDF iz HTML-a
- `Luxara-Pergole-Katalog.pdf` — gotov katalog

## Generisanje PDF-a
```bash
pip install weasyprint
python3 build.py
```

## Izmena sadržaja
Sav tekst, modeli, specifikacije i kontakt podaci se menjaju direktno u `katalog.html`.
Kontakt podaci na poslednjoj strani su placeholderi (`+381 ·· ··· ····`) — zameniti pravim podacima.

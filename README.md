# German Salary Intelligence

Wie haben sich die Entgelte in Deutschland von 2021 bis 2025 entwickelt? Das Projekt untersucht die Kaufkraft der Medianentgelte, Unterschiede zwischen den Bundesländern und die Entgeltstruktur in den IKT-Berufen. Daten zu gemeldeten Stellen ergänzen die Analyse bis November 2026.

**Hauptergebnis.** Von 2021 bis 2025 stieg das monatliche Bruttomedianentgelt in Deutschland in den IKT-Berufen von 5.302 auf 6.114 Euro und über alle Berufe hinweg von 3.516 auf 4.217 Euro. Die Entgelte in den IKT-Berufen blieben deutlich höher. Unter Berücksichtigung der Inflation sank die Kaufkraft des Medianentgelts in den IKT-Berufen, während sie über alle Berufe hinweg leicht zunahm.

## Power-BI-Bericht

| Seite | Inhalt |
|---|---|
| [Deutschland im Überblick](docs/images/Page1.png) | Nominale und preisbereinigte Medianentgelte, Reallohnentwicklung und Entgeltabstand der IKT-Berufe |
| [IKT-Berufe – Entgeltstruktur](docs/images/Page2.png) | Medianentgelte nach Berufsgruppe und Anforderungsniveau |
| [Bundesländer – Entgelt im Vergleich](docs/images/Page3.png) | Entgeltentwicklung und Abstand zum Bundesmedian |
| [IKT-Arbeitsmarkt – Entgelt und gemeldete Stellen](docs/images/Page4.png) | Entgelt, neu gemeldete Stellen, Vakanzdauer und Stellenbestand |

Öffne den [Bericht](PowerBI/german_salary_intelligence.pbix) in Power BI Desktop. Für eine Aktualisierung nach dem Download passe unter **Datenquelleneinstellungen** die Pfade der CSV-Quellen an den lokalen Ordner `Data` an und starte anschließend die Aktualisierung.

## Berechnungen reproduzieren

Führe im Hauptordner des Projekts in PowerShell folgenden Befehl aus:

```powershell
python .\scripts\build_earnings_analysis.py .\Data\source .\output
```

Das Skript erzeugt drei CSV-Dateien mit preisbereinigten Medianentgelten, dem Entgeltabstand der IKT-Berufe und den Abweichungen der Bundesländer vom Bundesmedian. Die CSV-Dateien für den Power-BI-Bericht liegen in `Data`.

Die Analyse basiert auf der Entgelt- und Stellenstatistik der Bundesagentur für Arbeit sowie auf Preis- und Lohnindizes von Destatis. Weitere Informationen stehen im [Analysebericht](docs/analysis_report.md) und in der [Methodik](docs/methodology.md).

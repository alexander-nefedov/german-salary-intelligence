# German Salary Intelligence

Wie haben sich die Entgelte in Deutschland von 2021 bis 2025 entwickelt? Das Projekt untersucht die Kaufkraft der Medianentgelte, Unterschiede zwischen den Bundesländern und die Entgeltstruktur in den IKT-Berufen. Daten zu gemeldeten Stellen ergänzen die Analyse bis November 2026.

## Ergebnisse auf einen Blick

- **Gehälter und Kaufkraft.** Von 2021 bis 2025 stieg das monatliche Bruttomedianentgelt in den IKT-Berufen von 5.302 auf 6.114 €, über alle Berufe hinweg von 3.516 auf 4.217 €. Preisbereinigt sank der IKT-Median um 2,5 %, während der Median aller Berufe um 1,4 % stieg.
- **Entgeltvorsprung der IKT-Berufe.** Der monatliche Abstand wuchs von 1.786 auf 1.897 €. Relativ zum Median aller Berufe sank er von 50,8 % auf 45,0 %.
- **Entgelt nach Anforderungsniveau.** 2025 lag die Softwareentwicklung beim Median über alle Anforderungsniveaus vorn, bei Expertentätigkeiten die IT-Netzwerktechnik. Der Abstand zwischen Experten- und Spezialistentätigkeiten betrug in der IT-Netzwerktechnik 1.731 € brutto im Monat, in der Softwareentwicklung 35 €.
- **Bundesländer.** Berlins Vorsprung gegenüber dem Bundesmedian stieg von 3,27 % auf 5,74 %. Brandenburgs Rückstand verringerte sich von 18,15 % auf 14,32 %.
- **Entgelt und gemeldete Stellen.** IT-Systemanalyse und Softwareentwicklung hatten 2025 höhere Medianentgelte als Informatik und IT-Netzwerktechnik. Zugleich wurden dort weniger neue Stellen gemeldet, und die abgeschlossenen Vakanzzeiten waren im Durchschnitt länger.
- **Stellenbestand 2026.** Von Januar bis Juli lag der Bestand gemeldeter IKT-Stellen jeweils unter dem Vorjahresmonat, von August bis November darüber. Im November betrug das Plus 1,24 %.

[Zum ausführlichen Analysebericht](docs/analysis_report.md)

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

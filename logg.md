# Logg

## 2026-12-22 (ca 3-4 h)
- Gjort: Kartlagt projektet, främst arbetat för att få en konceptuell bild av projektet, detta då majoriteten av de olika delarna som utgör detta projekt är nya koncept. Startade PostgreSQL 18 i en Docker-container med volym. Etablerat scheman och körde det från schema.sql.
- Beslut: Två tabeller, så att namn och URL bara lagras en gång per sida. succeeded har inget standardvärde, så att ett glömt resultat ger ett fel i stället för att räknas som lyckat.
- Strul: -.

## 2026-12-23 (kort)
- Gjort: Repetition av volymer och portar.

## 2026-12-26 (ca 1 h hittills)
- Gjort: Lade in KTH manuellt i databasen, en lyckad mätning och en timeout.
- Beslut: duration_ms är NULL vid timeout, eftersom väntetiden inte är en svarstid.
- Strul: Sparade https://kth:se utan felmeddelande. Hittade felet med SELECT och rättade med UPDATE.

## 2026-12-26
- Framöver ämnar jag att logga arbetet i slutet av varje dag, tidigare hade jag inte gjort det. Främst för att redovisa arbetet med hänsyn till tidsspannet. 
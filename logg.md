# Logg

## 2026-12-22 (ca 3-4 h)
- Gjort: Kartlagt projektet, främst arbetat för att få en konceptuell bild av projektet, detta då majoriteten av de olika delarna som utgör detta projekt är nya koncept. Startade PostgreSQL 18 i en Docker-container med volym. Etablerat scheman och körde det från schema.sql.
- Beslut: Två tabeller, så att namn och URL bara lagras en gång per sida. succeeded har inget standardvärde, så att ett glömt resultat ger ett fel i stället för att räknas som lyckat.
- Strul: -.

## 2026-12-23 (kort)
- Gjort: Repetition av volymer och portar.

## 2026-12-26 (ca 1,5 h, 14:45–20:30 med långa pauser)
- Gjort: Lade in KTH, en lyckad mätning och en timeout för hand. Första commit och push till GitHub. Skapade .venv och .gitignore, installerade httpx.
- Beslut: duration_ms är NULL vid timeout, eftersom väntetiden inte är en svarstid.
- Strul: Sparade https://kth:se utan felmeddelande. Hittade felet med SELECT och rättade med UPDATE.

## 2026-12-27 (16:28–17:00, ca 0,5 h hittills)
- Gjort: Tog bort databascontainern och skapade en ny med samma volym, och datan fanns kvar. Skapade requirements.txt och installerade psycopg.
- Lärt: Containern är utbytbar, eftersom programmet finns i imagen och datan i volymen.
- Strul: docker run misslyckades, eftersom -e saknades och det inte fanns något mellanslag före \.

## 2026-12-27 (00:01–01:20)
- Gjort: prober.py besöker kth.se, mäter svarstiden i ms och fångar nätverksfel. try_db.py hämtar aktiva adresser från databasen med psycopg.
- Beslut: Probern följer omdirigeringar, eftersom vi mäter det besökaren upplever. Lösenordet ligger i en miljövariabel och inte i koden.
- Strul: except ValueError fångade inte nätverksfel, det krävde httpx.RequestError. Inloggningen till databasen misslyckades på grund av fel värde i DATABASE_URL.

## 2026-12-28 (16.00 - 16.30)
- Gjort: prober.py hämtar aktiva adresser från databasen och besöker dem i en loop. Testad med KTH, SVT och en adress som inte finns. Lösenordet flyttades till .env, som Git ignorerar.
- Beslut: try ligger inne i loopen, så att en trasig sida inte stoppar mätningen av de andra.
- Strul: Docker Desktop var inte igång. Fel värde i .env gav misslyckad inloggning. Blandade ihop kolumnen id med Python-variabeln target_id.

## 2026-12-29 (ca 1 h 35 min hittills, 16:03–18:23 med 45 min paus)
- Gjort: Probern sparar både lyckade och misslyckade besök i databasen. Delade upp koden i probe() och main(). Skrev det första testet med pytest.
- Beslut: probe() besöker sidan och returnerar resultatet, medan main() sparar det. Då går mätningen att testa utan databas. Kod 200–299 räknas som lyckat.
- Strul: Fel indrag lade INSERT utanför loopen, så bara den sista sidan hade sparats, utan felmeddelande. Ett fel kolumnnamn i SQL-texten stoppade en körning mitt i, eftersom except bara fångar nätverksfel.
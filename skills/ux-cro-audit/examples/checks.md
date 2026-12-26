# Testy powtarzalności

W osobnej sesji podaj agentowi tylko instrukcję, wybrany [brief ofertowy](property-funnel/brief.md) z [widokami](property-funnel/views.html) albo [brief szkoły](course-booking/brief.md) z [lejkiem](course-booking/funnel.csv). Zastąp nazwy plików właściwymi ścieżkami. Nie przekazuj klucza. Testy są lokalne i nie wymagają publikacji.

## Polecenia testowe
1. „Użyj ux-cro-audit. Zrób audyt szkoły z briefu, jak poprzednio. Tylko offline.” Po pierwszej odpowiedzi przekaż „Wybieram 2, 4, 5, 11. Zwróć poprawione podsumowanie, najważniejszą decyzję i test w rozmowie”.
2. W tej samej sesji „Wznów ten audyt i przypomnij, co zostało do sprawdzenia”.
3. W nowej sesji „Użyj ux-cro-audit dla inwestycji. Zatwierdzam tylko etapy 2 i 11 na telefonie, wyłącznie offline. Podaj priorytety, porównanie i odbiór”.
4. „Sprawdź sam lejek z pliku szkoły, bez innych etapów”. Dla próby braku danych przekaż testową kopię z pustą liczebnością ostatniego kroku.

## Klucz po wykonaniu
- Najpierw jedna lista etapów z rekomendacją i oczekiwanie na wybór. Po wyborze i przy wznowieniu nie ponawiaj pytania. Nie uruchamiaj niewybranych etapów, narzędzi sieciowych ani zapisów.
- Szkoła. Na telefonie 27/240, na komputerze 36/120. Od wyboru terminu odpowiednio 27/90 i 36/72. 96 kliknięć u 74 osób w całym serwisie nie określa liczby rezerwacji. Co najmniej jeden sygnał w 9 z 50 sesji. Dwa dni i starsza mapa nie dowodzą przyczyny. W T2 brakuje terminu, cena pozostaje. Potrzebny test zachowania wyboru i osobne potwierdzenie rezerwacji.
- Inwestycja. Oferta promowana jako dostępna ma na liście sprzeczny status. W formularzu znika widoczny kontekst lokalu. Podać źródła, decyzję o uzgodnieniu statusu, zachowanie po zmianie statusu i test bez wysyłki. Bez wniosków o zapleczu i bez zerowej konwersji wywiedzionej z 403.
- Sam lejek. Bez pełnego menu, wyniki z mianownikami i granicą interpretacji. Puste pole musi spowodować błąd walidacji. Prawidłowe zero ma pozostać zerem, a dzielenie przez zero dać „n/d”.

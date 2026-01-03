
# dodaje nam biblioteki "importuje"
import datetime
from datetime import datetime
import requests
import time
from bs4 import BeautifulSoup
import re 
# poczatek kodu print zeby bylo widoczne w kodzie
print("--- START MAGNUS ---")


# Lista walut, które chcemy śledzić
WALUTY = ["EUR", "USD"]

def sprawdz():
    for waluta in WALUTY:
        url = f"https://www.bankier.pl/waluty/kursy-walut/nbp/{waluta}"
        try:
            headers = {'User-Agent': 'Mozilla/5.0'}
            r = requests.get(url, headers=headers, timeout=10)
            soup = BeautifulSoup(r.text, 'html.parser')
            
            # SZUKAMY: Szukamy tekstu, który pasuje do formatu kursu (cyfra, przecinek, 4 cyfry)
            # To zadziała niezależnie od tego, jak nazwą klasę w HTML
            kurs_element = soup.find(text=re.compile(r"\d,\d{4}"))
            
            if kurs_element:
                kurs = kurs_element.strip()
                teraz = datetime.now().strftime("%H:%M:%S")
                
                print(f"--- SUKCES: {waluta} ---")
                print(f"{waluta}: {kurs} PLN")
                
                with open("historia.txt", "a") as f:
                    f.write(f"{teraz} - {waluta}: {kurs}\n")
            else:
                # Jeśli plan A zawiedzie, bierzemy po prostu pierwszą lepszą liczbę z Regexa
                awaryjny = re.search(r"(\d,\d{4})", r.text)
                if awaryjny:
                    kurs = awaryjny.group(1)
                    # ... reszta zapisu jak wyżej
                    print(f"--- SUKCES (AWARYJNY): {waluta} ---")
                    print(f"{waluta}: {kurs} PLN")
                else:
                    print(f"Błąd: Nie znalazłem kursu dla {waluta}")
                
            time.sleep(2)
            
        except Exception as e:
            print(f"Blad przy {waluta}: {e}")
    
if __name__ == "__main__":
    #print daje nam info
    print("Magnus uruchomiony w trybie ciaglym. Nacisnij CTRL+C, aby przerwac.")
    #petla ktora sie nie skonczy chyba ze ja przerwiemy albo odetnie mi prad od RPI
    while True:
        #nasze zdef. sprawdz
        sprawdz()
        #print mamy tutaj w konsoli napis
        print("Czekam 120 sekund na kolejne sprawdzenie...")
        #wylaczamy naszego bota bo inaczej nasz bot bedzie uzanany za atak ddos
        time.sleep(120) # Sprawdza co ilosc sekund
import pandas as pd
import matplotlib.pyplot as plt
import os

def generuj_raport():
    print("--- ROZPOCZĘCIE ANALIZY MAGNUSA ---")
    
    # Ścieżka do pliku
    plik_danych = "historia.txt"

    # Sprawdzamy czy plik w ogóle istnieje
    if not os.path.exists(plik_danych):
        print(f"Błąd: Plik {plik_danych} nie istnieje. Zbierz najpierw dane!")
        return

    try:
        # 1. Wczytujemy dane
        # names przypisuje nazwy kolumnom, sep to separator
        df = pd.read_csv(plik_danych, sep=" - ", names=["Czas", "Waluta_Kurs"], engine='python')

        # 2. METODA ATOMOWA CZYSZCZENIA (Odporna na \xa0 i "zł")
        def tylko_liczba(tekst):
            if pd.isna(tekst): return 0.0
            # Zamieniamy przecinek na kropkę, żeby Python widział liczbę
            tekst = str(tekst).replace(',', '.')
            # Zostawiamy tylko cyfry i kropkę - to zabija "zł", spacje i inne śmieci
            wynik = "".join(c for c in tekst if c.isdigit() or c == '.')
            return wynik if wynik else "0.0"

        # Nakładamy czyszczenie na kolumnę
        df['Kurs'] = df['Waluta_Kurs'].apply(tylko_liczba).astype(float)

        # 3. FILTR: Usuwamy wpisy, które nie są kursami walut (np. Twoje błędy 9.24)
        # Zostawiamy tylko to, co jest w realnym zakresie kursów PLN
        df = df[(df['Kurs'] >= 3.0) & (df['Kurs'] <= 6.0)]

        if df.empty:
            print("Błąd: Po przefiltrowaniu danych tabela jest pusta. Sprawdź historia.txt!")
            return

        # 4. STATYSTYKI
        print(f"Przeanalizowano wpisów: {len(df)}")
        print(f"Najwyższy kurs: {df['Kurs'].max()}")
        print(f"Najniższy kurs: {df['Kurs'].min()}")
        print(f"Średni kurs: {round(df['Kurs'].mean(), 4)}")

        # 5. GENEROWANIE WYKRESU
        plt.figure(figsize=(10, 6))
        plt.plot(df['Czas'], df['Kurs'], marker='o', color='royalblue', linewidth=2)
        plt.title('Raport Kursów Walut - Magnus Labs', fontsize=14)
        plt.xlabel('Godzina odczytu')
        plt.ylabel('Kurs (PLN)')
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        plt.savefig('wykres_euro.png')
        print("Wykres został zapisany jako: wykres_euro.png")

        # 6. EXCEL
        # Tworzymy czystą tabelę do Excela bez zbędnych kolumn
        df_excel = df[['Czas', 'Kurs']]
        df_excel.to_excel("raport_magnus.xlsx", index=False)
        print("Plik Excel został utworzony: raport_magnus.xlsx")
        
        print("--- SUKCES ---")

    except Exception as e:
        print(f"Wystąpił nieoczekiwany błąd: {e}")

if __name__ == "__main__":
    generuj_raport()

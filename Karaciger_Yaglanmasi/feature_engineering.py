import pandas as pd
import numpy as np

def create_dynamic_features(input_path, output_path):
    print(f"'{input_path}' dosyasi okunuyor...")
    df = pd.read_csv(input_path)

    # 1. Veriyi id ve zaman (days) bazinda sirala
    df = df.sort_values(by=['id', 'days']).reset_index(drop=True)

    # Dinamik olarak degisen tahlil/olcum sutunlarini belirleyelim
    # Sabit (demografik) olanlari haric tutuyoruz
    static_cols = ['id', 'days', 'age', 'male', 'weight', 'height', 'bmi', 'case.id', 'futime', 'status']
    dynamic_cols = [col for col in df.columns if col not in static_cols]
    
    print(f"Dinamik tahlil sutunlari tespit edildi: {dynamic_cols}")

    # 2. Gecikmeli Ozellikleri (Lagged Features) Olusturma
    print("Gecikmeli (prev_*) ozellikler ve degisim hizlari hesaplaniyor...")
    
    grouped = df.groupby('id')
    
    # Onceki 'days' degerini alalim (gecen sureyi bulmak icin)
    df['prev_days'] = grouped['days'].shift(1)
    df['days_passed'] = df['days'] - df['prev_days']

    for col in dynamic_cols:
        # Onceki tahlil sonucunu getir
        df[f'prev_{col}'] = grouped[col].shift(1)
        
        # Degisim Hizi (Rate of Change) hesapla
        # Formul: (Mevcut - Onceki) / Gecen Gun
        # Eger gecen gun 0 ise (teorik olarak pivotta birlestirildi ama guvenlik amaciyla) 0 yapalim
        rate_col_name = f'{col}_change_rate'
        
        # Degisimi hesaplarken NaN'lara karsi guvenli bölme islemi
        delta_val = df[col] - df[f'prev_{col}']
        
        df[rate_col_name] = np.where(
            (df['days_passed'] > 0) & (df['days_passed'].notnull()),
            delta_val / df['days_passed'],
            np.nan
        )

    # Model egitiminde prev_days ve days_passed sutunlarini da feature olarak verebiliriz.
    # Ozellikle 'days_passed' (iki tahlil arasindaki sure) cok onemli bir gostergedir.

    # Dosyayi disari aktar
    print(f"Feature engineering tamamlandi. '{output_path}' olarak kaydediliyor...")
    df.to_csv(output_path, index=False)
    print("Kayit islemi basarili!")

if __name__ == "__main__":
    input_file = r"C:\Users\EXCALIBUR\OneDrive\Masaüstü\karaciger_yaglanmasi\Karaciger_Yaglanmasi\nafld_birlesik_islenmis.csv"
    output_file = r"C:\Users\EXCALIBUR\OneDrive\Masaüstü\karaciger_yaglanmasi\Karaciger_Yaglanmasi\nafld_dinamik_ozellikler.csv"
    create_dynamic_features(input_file, output_file)

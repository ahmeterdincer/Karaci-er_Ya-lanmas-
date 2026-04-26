import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from data_viewers import DataViewers
from data_preprocessing import Preprocessing

# Verileri yükle
dosya1=r"C:\Users\EXCALIBUR\OneDrive\Masaüstü\Karaciger_Yaglanmasi\nafld1.csv"
dosya2=r"C:\Users\EXCALIBUR\OneDrive\Masaüstü\Karaciger_Yaglanmasi\nafld2.csv"
df_1 = pd.read_csv(dosya1)
df_2 = pd.read_csv(dosya2)

# Orijinal veriyi bozmamak icin cikti dosyalari
dosya1_cikis = dosya1.replace('.csv', '_islenmis.csv')
dosya2_cikis = dosya2.replace('.csv', '_pivotlu_islenmis.csv')
dosya_birlesik_cikis = dosya1.replace('nafld1.csv', 'nafld_birlesik_islenmis.csv')
# print("nafld2 bos verileri \n",df_2.isnull().sum())

# DataViewers sınıfını kullanarak df_1'i görselleştir
# viewer = DataViewers()
# viewer.display_distributions(df_1)
#preprocessing
df1_preprocessing= Preprocessing()
df_1 = df1_preprocessing.Null_Data_Clear(df_1)

#nafld2'yi pivotlayip yayalim
df_2 = df1_preprocessing.pivot_data(df_2)
# Pivotlanan yerlerde olusan bos test sonuclarini hasta medianlariyla dolduralim
df_2.fillna(df_2.median(numeric_only=True), inplace=True)

# featureScaling çağrılırken argüman sırasının doğruluğunu kontrol et
if 'age' not in df_1.columns or 'chol' not in df_2.columns:
    raise ValueError("HATA: DataFramelerin sırası yanlış! Lütfen featureScaling'e (nafld1, nafld2) şeklinde gönderin.")

df_1, df_2 = df1_preprocessing.featureScaling(df_1, df_2)
df_1.to_csv(dosya1_cikis, index=False)
df_2.to_csv(dosya2_cikis, index=False)

# Iki dosyayi id bazinda birlestirip yeni bir dosya olarak kaydedelim
# df_2 (longitudinal veriler) ile df_1 (sabit hasta verileri) 'left' merge ile birlesir.
# Boylece her hastanin farkli gunlerdeki 'days' sonuclarinin yanina o hastanin yasi, boyu vb. eklenmis olur.
df_birlesik = pd.merge(df_2, df_1, on='id', how='left')
df_birlesik.to_csv(dosya_birlesik_cikis, index=False)
print("Veriler basariyla islendi ve 'nafld_birlesik_islenmis.csv' dosyasi olusturuldu.")
# print("\n\nİSLEMDEN SONRA\n\n")
# print("nafld1 bos verileri \n",df_1.isnull().sum())
# print("nafld2 bos verileri \n",df_2.isnull().sum())


#VERİ İSLEME BİTTİ SİMDİ ALGORİTMA SEİP MODELİ EGİTCEM
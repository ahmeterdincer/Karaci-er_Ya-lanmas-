import pandas as pd
from sklearn.impute import SimpleImputer
class Preprocessing:

    """Veri önişleme sınıfı"""
    
#Eksik veri giderme Height-mean Weight-median BMI-median
    def Null_Data_Clear(self,df:pd.DataFrame):
        #Doğru argüman girildi mi ?
        if not isinstance(df,pd.DataFrame):
            raise TypeError(f"Hata : DataFrame girilmesi beklenen parametreye {type(df).__name__} girildi")
        #weight ve bmi
        imputer_1= SimpleImputer(strategy='median')
        df[['weight','bmi']] = imputer_1.fit_transform(df[['weight','bmi']])
        #height
        imputer_2=SimpleImputer(strategy='mean')
        df[['height']]= imputer_2.fit_transform(df[['height']])
        return df
        
    def pivot_data(self, df2:pd.DataFrame):
        # nafld2 veri setini id ve days sabitiyle genisletiyoruz.
        # Ayni hastanin ayni gunku cift kayitlari (3817 adet) mean ile ortalandi.
        df2_pivoted = df2.pivot_table(index=['id', 'days'], columns='test', values='value', aggfunc='mean').reset_index()
        # Pivotlama sayesinde kategorik olan 'test' ozelligi sutunlara dagildi. Bu yuzden encode etmeye gerek kalmadi. (Orn: Hdl = Sutun 1)
        # Sifir kalintilari varsa (bazi adamlar ayni gun sadece chol ölcmus bmi ölcmemis) onlari da yine medyan ile doldurabiliriz.
        return df2_pivoted

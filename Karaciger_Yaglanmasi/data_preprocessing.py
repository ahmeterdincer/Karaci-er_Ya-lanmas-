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

    def featureScaling(self, df1, df2):
        """
        Sürekli sayısal verileri ölçeklendirir (scaling).
        ID'ler, binary (0/1) veriler ve kategorik metinler ölçeklendirilmez.
        """
        from sklearn.preprocessing import StandardScaler
        
        # df1 (nafld1) için scale edilecek sürekli değişkenler: age, weight, height, bmi, futime
        cols_to_scale_df1 = ['age', 'weight', 'height', 'bmi', 'futime']
        cols_df1 = [col for col in cols_to_scale_df1 if col in df1.columns]
        
        if cols_df1:
            scaler1 = StandardScaler()
            df1[cols_df1] = scaler1.fit_transform(df1[cols_df1])
            
        # df2_pivoted (nafld2) için scale edilecek sürekli değişkenler: pivot sonrasi dagilan butun testler.
        # id ve days sutunlarini olceklendirme disinda (ham) birakiyoruz cunku hastanin guncel baslangic zamani ile oynamamaliyiz.
        cols_to_scale_df2 = [col for col in df2.columns if col not in ['id', 'days']]
        
        if cols_to_scale_df2:
            scaler2 = StandardScaler()
            df2[cols_to_scale_df2] = scaler2.fit_transform(df2[cols_to_scale_df2])
            
        return df1, df2

        
        
        
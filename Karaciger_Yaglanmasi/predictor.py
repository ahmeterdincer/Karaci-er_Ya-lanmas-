import pandas as pd
import numpy as np
import joblib

class NAFLDPredictor:
    def __init__(self, cold_start_model_path='cold_start_model.pkl', tracker_model_path='tracker_model.pkl'):
        """
        Modelleri projeye baslarken bir kez bellege yukler.
        """
        try:
            self.model_A = joblib.load(cold_start_model_path)
            self.model_B = joblib.load(tracker_model_path)
            print("Modeller basariyla yuklendi.")
        except Exception as e:
            print(f"Hata: Modeller yuklenemedi. Egitim adimini tamamladiginizdan emin olun. Detay: {e}")
        
        # Beklenen temel ozellikler
        self.base_features = ['age', 'male', 'weight', 'height', 'bmi', 'chol', 'dbp', 'fib4', 'hdl', 'sbp', 'smoke']
        
        # Dinamik (gecmis) ozellikler (Tam olarak XGBoost'un egitildigi sira)
        self.dynamic_features = [
            'prev_days', 'prev_chol', 'chol_change_rate', 'prev_dbp', 'dbp_change_rate', 
            'prev_fib4', 'fib4_change_rate', 'prev_hdl', 'hdl_change_rate', 
            'prev_sbp', 'sbp_change_rate', 'prev_smoke', 'smoke_change_rate', 'days_passed'
        ]

    def _prepare_data(self, json_data):
        """ Gelen json/dict verisini pandas DataFrame'e cevirir """
        return pd.DataFrame([json_data])

    def predict(self, json_data):
        """
        Ana tahmin fonksiyonu.
        JSON (dict) tipinde veri alir.
        Eger veride 'days_passed' (gecmis kayit) varsa Tracker(B) modelini calistirir.
        Yoksa Cold Start(A) modelini calistirir.
        """
        df = self._prepare_data(json_data)
        
        # Gelecek tahlillerde eksik olabilecek base sutunlari 0/nan doldur
        for col in self.base_features:
            if col not in df.columns:
                df[col] = np.nan

        # Model Secimi
        # Eger json icinde 'days_passed' var ise ve degeri Null/None degilse Tracker modeline git
        is_tracker = False
        if 'days_passed' in df.columns and pd.notnull(df.iloc[0]['days_passed']):
            # B modelinin tum dinamik sutunlarinin eksiksiz oldugundan emin ol
            for col in self.dynamic_features:
                if col not in df.columns:
                    df[col] = np.nan
            is_tracker = True

        if is_tracker:
            model_type = "Tracker (Model B)"
            features = self.base_features + self.dynamic_features
            
            # DataFrame'in modelin bekledigi sirada olmasini garantiye al
            X = df[features]
            
            # Predict
            risk_prob = self.model_B.predict_proba(X)[0][1] # Pozitif (1) olma olasiligi
            
        else:
            model_type = "Cold Start (Model A)"
            X = df[self.base_features]
            
            # Predict
            risk_prob = self.model_A.predict_proba(X)[0][1]
        
        # Yuzdelik format
        risk_score_pct = round(risk_prob * 100, 2)
        
        # Yorum olusturma mantigi
        advice = self._generate_advice(json_data, risk_score_pct, is_tracker)

        return {
            "model_used": model_type,
            "risk_score_percentage": risk_score_pct,
            "status": 1 if risk_prob >= 0.40 else 0, # Hassasiyeti(Recall) yukseltmek icin esik 0.40'a cekildi
            "advice": advice
        }
        
    def _generate_advice(self, data, risk_score, is_tracker):
        """ Risk skoruna ve tahlillere gore dinamik tavsiye ureten sistem """
        advice = f"Karaciger Yaglanmasi risk skorunuz: %{risk_score}. "
        
        if risk_score >= 70:
            advice += "Risk seviyeniz YUKSEK. Lutfen en kisa surede uzman bir hekime basvurun. "
        elif risk_score >= 40:
            advice += "Risk seviyeniz ORTA. Beslenmenize ve yasam tarziniza dikkat etmelisiniz. "
        else:
            advice += "Risk seviyeniz DUSUK. Saglikli yasam aliskanliklariniza devam edin. "
            
        # Tracker ise trend yorumu ekle
        if is_tracker:
            if data.get('hdl_change_rate', 0) < 0:
                advice += "Gecmis tahlillerinize gore HDL (iyi kolesterol) degerinizde dusus trendi var, bu durumu doktorunuzla gorusun. "
            if data.get('bmi', 0) > 25 and data.get('bmi', 0) > data.get('prev_bmi', 999): # Eger boyle bir ozellik eklendiyse (su an yok ama genisletilebilir)
                advice += "Vucut Kitle Indeksinizdeki artis riski tetikleyebilir."
                
        return advice

# --- API Test Bloğu ---
if __name__ == "__main__":
    print("--- NAFLD PREDICTOR TEST ---")
    predictor = NAFLDPredictor()
    
    # Ornek 1: Ilk kez gelen hasta (Cold Start)
    cold_start_json = {
        "id": 9999,
        "age": 45,
        "male": 1,
        "weight": 85.0,
        "height": 175.0,
        "bmi": 27.7,
        "chol": 1.2,
        "dbp": -0.5,
        "fib4": 0.1,
        "hdl": -1.2,
        "sbp": 0.5,
        "smoke": 0
    }
    
    # Ornek 2: Gecmisi olan hasta (Tracker)
    tracker_json = {
        "id": 9999,
        "age": 45,
        "male": 1,
        "weight": 85.0,
        "height": 175.0,
        "bmi": 27.7,
        "chol": 1.5,
        "dbp": -0.2,
        "fib4": 0.3,
        "hdl": -1.8, # hdl dusmus
        "sbp": 0.8,
        "smoke": 0,
        # Tracker fieldlari API'yi yazacak kisi DB'den hesaplayip yollayabilir veya json icinde gelebilir
        "prev_chol": 1.2,
        "prev_dbp": -0.5,
        "prev_fib4": 0.1,
        "prev_hdl": -1.2,
        "prev_sbp": 0.5,
        "prev_smoke": 0,
        "days_passed": 180, # 6 ay gecmis
        "chol_change_rate": (1.5 - 1.2) / 180,
        "dbp_change_rate": (-0.2 - -0.5) / 180,
        "fib4_change_rate": (0.3 - 0.1) / 180,
        "hdl_change_rate": (-1.8 - -1.2) / 180, # negatif hdl change rate -> tavsiye tetikler
        "sbp_change_rate": (0.8 - 0.5) / 180,
        "smoke_change_rate": 0
    }

    print("\n[TEST 1] Yeni Hasta (Model A) cagrisi yapiliyor...")
    res1 = predictor.predict(cold_start_json)
    for k, v in res1.items():
        print(f"{k}: {v}")

    print("\n[TEST 2] Takipteki Hasta (Model B) cagrisi yapiliyor...")
    res2 = predictor.predict(tracker_json)
    for k, v in res2.items():
        print(f"{k}: {v}")

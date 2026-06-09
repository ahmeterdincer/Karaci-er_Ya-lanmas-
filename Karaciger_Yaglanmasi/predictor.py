import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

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
            "status": 1 if risk_prob >= 0.50 else 0, # F1 skorunu dengelemek icin esik 0.50'ye cekildi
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

    def generate_tracker_plot(self, data, save_path="hasta_takip_grafik.png"):
        """ Her bir metrik ve Risk Skoru icin ayri ayri cizgi grafikleri olusturur """
        # Guncel risk skoru (Tracker ile hesapla)
        curr_result = self.predict(data)
        curr_risk = curr_result.get("risk_score_percentage", 0)
        
        # Eger veri setinde ekstra history (gecmis) dizileri varsa onlari kullan, yoksa sadece 2 noktali (Onceki ve Guncel) cizgi ciz
        has_history = "history_dates" in data
        
        if has_history:
            x_labels = data["history_dates"]
        else:
            x_labels = ['Gecmis', 'Guncel']
            
        metrics = ['chol', 'hdl', 'dbp', 'sbp', 'fib4']
        labels = ['Kolesterol', 'Iyi Kolesterol (HDL)', 'Kucuk Tansiyon', 'Buyuk Tansiyon', 'FIB-4 Skoru']
        
        # Ekrani 2 satir, 3 sutun (toplam 6 kutu) seklinde bolelim
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        fig.suptitle(f"Hasta Takip Analizi - ID: {data.get('id', 'Bilinmiyor')}", fontsize=16, fontweight='bold')
        
        axes = axes.flatten() # 2 boyutlu diziyi tek boyuta indir
        
        # Tahlil grafikleri (Ilk 5 kutu)
        for i, (m, l) in enumerate(zip(metrics, labels)):
            if has_history and f'history_{m}' in data:
                y_vals = data[f'history_{m}']
            elif m in data and f'prev_{m}' in data:
                y_vals = [data[f'prev_{m}'], data[m]]
            else:
                y_vals = []
                
            if y_vals:
                # Eger x ekseni etiketi sayisi deger sayisindan fazlaysa (mesela risk skoru icin sonradan eklenmis), esitle
                current_x_labels = x_labels[-len(y_vals):]
                
                # Cizgi grafigi ciz
                axes[i].plot(current_x_labels, y_vals, marker='o', markersize=8, linewidth=2, color='#2c3e50')
                axes[i].set_title(l, fontweight='bold')
                axes[i].grid(True, linestyle='--', alpha=0.7)
                
                # Degerleri noktalarin ustune yazdir
                for j, val in enumerate(y_vals):
                    axes[i].annotate(f"{val:.2f}", (current_x_labels[j], y_vals[j]), textcoords="offset points", xytext=(0,10), ha='center', fontweight='bold')
            else:
                axes[i].text(0.5, 0.5, 'Veri Yok', ha='center', va='center', fontsize=12)
                axes[i].set_title(l, fontweight='bold')
                    
        # 6. kutuya Risk Skoru grafigini ciz
        risk_axes = axes[5]
        
        if has_history and "history_risk" in data:
            risk_vals = data["history_risk"] + [curr_risk]
        else:
            # 1. Gecmis Risk Skorunu Hesapla (Model A'yi gecmis verilerle calistirarak)
            prev_data = {
                "id": data.get("id"), "age": data.get("age"), "male": data.get("male"), 
                "weight": data.get("weight"), "height": data.get("height"), "bmi": data.get("bmi"),
                "chol": data.get("prev_chol", data.get("chol")), 
                "dbp": data.get("prev_dbp", data.get("dbp")), 
                "fib4": data.get("prev_fib4", data.get("fib4")),
                "hdl": data.get("prev_hdl", data.get("hdl")), 
                "sbp": data.get("prev_sbp", data.get("sbp")),
                "smoke": data.get("prev_smoke", data.get("smoke"))
            }
            prev_result = self.predict(prev_data)
            prev_risk = prev_result.get("risk_score_percentage", 0)
            risk_vals = [prev_risk, curr_risk]
        
        # Risk artiyorsa kirmizi, dusuyorsa yesil cizgi (Son degisime gore)
        risk_color = '#e74c3c' if risk_vals[-1] > risk_vals[0] else '#27ae60'
        current_risk_x_labels = x_labels[-len(risk_vals):]
        
        risk_axes.plot(current_risk_x_labels, risk_vals, marker='s', markersize=10, linewidth=3, color=risk_color)
        risk_axes.set_title("Karaciger Yaglanmasi Riski (%)", fontweight='bold', color=risk_color)
        risk_axes.grid(True, linestyle='--', alpha=0.7)
        risk_axes.set_ylim(0, 100) # Risk 0-100 arasi yuzdelik
        
        for j, val in enumerate(risk_vals):
            risk_axes.annotate(f"%{val:.1f}", (current_risk_x_labels[j], risk_vals[j]), textcoords="offset points", xytext=(0,10), ha='center', fontweight='bold', color=risk_color)

        fig.tight_layout(rect=[0, 0.03, 1, 0.95]) # Ust baslik icin bosluk birak
        plt.savefig(save_path, dpi=300)
        plt.close()
        print(f"Detayli cizgi grafikleri olusturuldu: '{save_path}'")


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
        "chol": 210.0,  # Gercekci Kolesterol (mg/dL)
        "dbp": 80.0,    # Gercekci Kucuk Tansiyon (mmHg)
        "fib4": 1.5,    # Gercekci FIB-4 skoru
        "hdl": 45.0,    # Gercekci HDL (mg/dL)
        "sbp": 125.0,   # Gercekci Buyuk Tansiyon (mmHg)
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
        "chol": 245.0,  # Guncel Kolesterol
        "dbp": 88.0,    # Guncel Kucuk Tansiyon
        "fib4": 2.8,    # Guncel FIB-4
        "hdl": 32.0,    # Guncel HDL (dusmus)
        "sbp": 138.0,   # Guncel Buyuk Tansiyon
        "smoke": 0,
        # Tracker fieldlari API'yi yazacak kisi DB'den hesaplayip yollayabilir veya json icinde gelebilir
        "prev_chol": 210.0,
        "prev_dbp": 80.0,
        "prev_fib4": 1.5,
        "prev_hdl": 45.0,
        "prev_sbp": 125.0,
        "prev_smoke": 0,
        "days_passed": 180, # 6 ay gecmis
        "chol_change_rate": (245.0 - 210.0) / 180,
        "dbp_change_rate": (88.0 - 80.0) / 180,
        "fib4_change_rate": (2.8 - 1.5) / 180,
        "hdl_change_rate": (32.0 - 45.0) / 180, # negatif hdl change rate -> tavsiye tetikler
        "sbp_change_rate": (138.0 - 125.0) / 180,
        "smoke_change_rate": 0,
        
        # --- API Yapan Kisi Icin Gorsellestirme Desteği ---
        # Gorsellestirme icin daha uzun bir gecmis eklenebilir. Yoksa default calisir.
        "history_dates": ["2 Yil Once", "1 Yil Once", "6 Ay Once", "Guncel"],
        "history_chol": [180.0, 195.0, 210.0, 245.0],
        "history_hdl": [55.0, 50.0, 45.0, 32.0],
        "history_dbp": [72.0, 75.0, 80.0, 88.0],
        "history_sbp": [115.0, 120.0, 125.0, 138.0],
        "history_fib4": [0.8, 1.1, 1.5, 2.8],
        "history_risk": [15.0, 25.5, 42.0] # Son (Guncel) riski kod kendisi ekleyecek
    }


    print("\n[TEST 1] Yeni Hasta (Model A) cagrisi yapiliyor...")
    res1 = predictor.predict(cold_start_json)
    for k, v in res1.items():
        print(f"{k}: {v}")

    print("\n[TEST 2] Takipteki Hasta (Model B) cagrisi yapiliyor...")
    res2 = predictor.predict(tracker_json)
    for k, v in res2.items():
        print(f"{k}: {v}")

    # Gorsellestirme testini calistir
    print("\n[TEST 3] Takip Grafigi Olusturuluyor...")
    predictor.generate_tracker_plot(tracker_json)

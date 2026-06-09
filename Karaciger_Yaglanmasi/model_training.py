import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import GroupShuffleSplit, RandomizedSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, f1_score, recall_score
import xgboost as xgb

def train_models(data_path):
    print(f"'{data_path}' okunuyor...")
    df = pd.read_csv(data_path)

    # 1. Data Split (GroupKFold mantigi - Hasta bazli split)
    # Ayni hasta (id) hem train'de hem test'te olmamali (Data Leakage onleme)
    print("Veri Train-Test olarak (hasta bazli) ayriliyor...")
    gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    train_idx, test_idx = next(gss.split(df, groups=df['id']))

    train_df = df.iloc[train_idx].copy()
    test_df = df.iloc[test_idx].copy()
    
    print(f"Train satirlari: {len(train_df)}, Test satirlari: {len(test_df)}")

    # Temel (Anlik) Ozellikler (Cold Start icin)
    base_features = ['age', 'male', 'weight', 'height', 'bmi', 'chol', 'dbp', 'fib4', 'hdl', 'sbp', 'smoke']
    target = 'status'

    # --- MODEL A (COLD START) Egitimi ---
    print("\n--- MODEL A (COLD START - Random Forest) EGITIMI ---")
    
    X_train_A = train_df[base_features]
    y_train_A = train_df[target]
    
    X_test_A = test_df[base_features]
    y_test_A = test_df[target]

    # Scikit-learn RF NaN deger sevmez, bu yuzden pipeline ile imputer koyuyoruz.
    pipeline_A = Pipeline([
        ('imputer', SimpleImputer(strategy='median')),
        ('rf', RandomForestClassifier(class_weight='balanced', random_state=42, n_jobs=-1))
    ])

    param_grid_A = {
        'rf__n_estimators': [100, 200, 300],
        'rf__max_depth': [4, 6, 8], # Overfittingi engellemek icin max_depth dusuruldu
        'rf__min_samples_leaf': [5, 10, 15], # Overfittingi engellemek icin eklendi
        'rf__min_samples_split': [10, 20] # Overfittingi engellemek icin eklendi
    }

    print("Model A icin RandomizedSearchCV basliyor...")
    search_A = RandomizedSearchCV(
        pipeline_A, 
        param_distributions=param_grid_A, 
        n_iter=10, # Biraz daha fazla iterasyon
        scoring='f1', # F1 skorunu optimize et
        cv=3, 
        random_state=42,
        n_jobs=-1
    )
    
    search_A.fit(X_train_A, y_train_A)
    best_model_A = search_A.best_estimator_
    print(f"Model A En Iyi Parametreler: {search_A.best_params_}")


    threshold_A = 0.50
    y_pred_proba_A = best_model_A.predict_proba(X_test_A)[:, 1]
    y_pred_A = (y_pred_proba_A >= threshold_A).astype(int)

    print(f"Model A - Test Sonuclari (Esik: {threshold_A}):")
    print(classification_report(y_test_A, y_pred_A))
    print(f"Recall: {recall_score(y_test_A, y_pred_A):.4f} | F1-Score: {f1_score(y_test_A, y_pred_A):.4f}")

    joblib.dump(best_model_A, 'cold_start_model.pkl')
    print("Model A 'cold_start_model.pkl' olarak kaydedildi.")


    # --- MODEL B (TRACKER) Egitimi ---
    print("\n--- MODEL B (TRACKER - XGBoost) EGITIMI ---")
    
    # Tracker modeli icin sadece GECMİSİ OLAN (prev_days NaN olmayan) verileri filtreleyelim
    tracker_train_df = train_df[train_df['prev_days'].notnull()].copy()
    tracker_test_df = test_df[test_df['prev_days'].notnull()].copy()
    
    # Dynamic feature listesi (prev_* ve *_change_rate)
    dynamic_features = [col for col in df.columns if col.startswith('prev_') or col.endswith('_change_rate')]
    dynamic_features.append('days_passed')
    
    features_B = base_features + dynamic_features
    print(f"Tracker Ozellik Sayisi: {len(features_B)}")

    X_train_B = tracker_train_df[features_B]
    y_train_B = tracker_train_df[target]
    
    X_test_B = tracker_test_df[features_B]
    y_test_B = tracker_test_df[target]

    # XGBoost, DataFrame ile dogrudan NaN'lari handle edebilir.
    # Sınıf dengesizliği için temel ağırlık
    pos_weight = (len(y_train_B) - y_train_B.sum()) / y_train_B.sum() if y_train_B.sum() > 0 else 1
    
    xgb_model = xgb.XGBClassifier(
        use_label_encoder=False,
        eval_metric='logloss',
        random_state=42,
        n_jobs=-1
    )

    # Overfitting'i onleyici hiperparametreler
    param_grid_B = {
        'n_estimators': [100, 150, 200],
        'max_depth': [3, 4, 5], # Agac derinligi kisitlandi
        'learning_rate': [0.01, 0.05, 0.1],
        'subsample': [0.7, 0.8, 0.9], # Overfitting engellemek icin veri ornekleme
        'colsample_bytree': [0.7, 0.8, 0.9], # Overfitting engellemek icin sutun ornekleme
        'scale_pos_weight': [pos_weight, pos_weight * 1.2]
    }

    print("Model B icin RandomizedSearchCV basliyor...")
    search_B = RandomizedSearchCV(
        xgb_model, 
        param_distributions=param_grid_B, 
        n_iter=10, 
        scoring='f1', # F1 skorunu optimize et
        cv=3, 
        random_state=42,
        n_jobs=-1
    )

    search_B.fit(X_train_B, y_train_B)
    best_model_B = search_B.best_estimator_
    print(f"Model B En Iyi Parametreler: {search_B.best_params_}")

    
    threshold_B = 0.50
    y_pred_proba_B = best_model_B.predict_proba(X_test_B)[:, 1]
    y_pred_B = (y_pred_proba_B >= threshold_B).astype(int)

    print(f"Model B - Test Sonuclari (Esik: {threshold_B}):")
    print(classification_report(y_test_B, y_pred_B))
    print(f"Recall: {recall_score(y_test_B, y_pred_B):.4f} | F1-Score: {f1_score(y_test_B, y_pred_B):.4f}")

    joblib.dump(best_model_B, 'tracker_model.pkl')
    print("Model B 'tracker_model.pkl' olarak kaydedildi.")


if __name__ == "__main__":
    data_file = r"C:\Users\EXCALIBUR\OneDrive\Masaüstü\karaciger_yaglanmasi\Karaciger_Yaglanmasi\nafld_dinamik_ozellikler.csv"
    train_models(data_file)

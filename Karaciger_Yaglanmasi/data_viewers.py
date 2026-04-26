import matplotlib.pyplot as plt
import seaborn as sns

class DataViewers:
    """Veri görselleştirme sınıfı"""
    
    def __init__(self):
        self.setup_style()
    
    def setup_style(self):
        """Görselleştirme stilini ayarla"""
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (16, 12)
    
    def display_distributions(self, df):
        """
        Weight, Height, BMI ve Case.ID sütunlarının dağılımını göster
        
        Parameters:
        -----------
        df : pandas DataFrame
            Görselleştirilecek dataframe
        """
        # Stil ayarla   
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (16, 12)

        # Tek sayfada Görünüm
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('NAFLD1 - Weight, Height, BMI ve Case.ID Veri Dağılımları', 
                 fontsize=16, fontweight='bold', y=0.995)

        # 1. Weight Dağılımı
        ax1 = axes[0, 0]
        weight_data = df['weight'].dropna()
        ax1.hist(weight_data, bins=50, color='#3498db', alpha=0.7, edgecolor='black')
        ax1.axvline(weight_data.mean(), color='red', linestyle='--', linewidth=2, label=f'Ortalama: {weight_data.mean():.2f}')
        ax1.axvline(weight_data.median(), color='green', linestyle='--', linewidth=2, label=f'Medyan: {weight_data.median():.2f}')
        ax1.set_title('WEIGHT (Kilo) Dağılımı', fontsize=12, fontweight='bold')
        ax1.set_xlabel('Weight (kg)', fontsize=10)
        ax1.set_ylabel('Frekans', fontsize=10)
        ax1.legend(fontsize=9)
        ax1.grid(True, alpha=0.3)
        print(f"\nWeight İstatistikleri:")
        print(f"  Boş Veri Sayısı: {df['weight'].isnull().sum()}")
        print(f"  Min: {weight_data.min():.2f}, Max: {weight_data.max():.2f}")
        print(f"  Ortalama: {weight_data.mean():.2f}, Std Dev: {weight_data.std():.2f}")

        # 2. Height Dağılımı
        ax2 = axes[0, 1]
        height_data = df['height'].dropna()
        ax2.hist(height_data, bins=50, color='#2ecc71', alpha=0.7, edgecolor='black')
        ax2.axvline(height_data.mean(), color='red', linestyle='--', linewidth=2, label=f'Ortalama: {height_data.mean():.2f}')
        ax2.axvline(height_data.median(), color='orange', linestyle='--', linewidth=2, label=f'Medyan: {height_data.median():.2f}')
        ax2.set_title('HEIGHT (Boy) Dağılımı', fontsize=12, fontweight='bold')
        ax2.set_xlabel('Height (cm)', fontsize=10)
        ax2.set_ylabel('Frekans', fontsize=10)
        ax2.legend(fontsize=9)
        ax2.grid(True, alpha=0.3)
        print(f"\nHeight İstatistikleri:")
        print(f"  Boş Veri Sayısı: {df['height'].isnull().sum()}")
        print(f"  Min: {height_data.min():.2f}, Max: {height_data.max():.2f}")
        print(f"  Ortalama: {height_data.mean():.2f}, Std Dev: {height_data.std():.2f}")

        # 3. BMI Dağılımı
        ax3 = axes[1, 0]
        bmi_data = df['bmi'].dropna()
        ax3.hist(bmi_data, bins=50, color='#e74c3c', alpha=0.7, edgecolor='black')
        ax3.axvline(bmi_data.mean(), color='blue', linestyle='--', linewidth=2, label=f'Ortalama: {bmi_data.mean():.2f}')
        ax3.axvline(bmi_data.median(), color='purple', linestyle='--', linewidth=2, label=f'Medyan: {bmi_data.median():.2f}')
        ax3.set_title('BMI (Vücut Kitle İndeksi) Dağılımı', fontsize=12, fontweight='bold')
        ax3.set_xlabel('BMI (kg/m²)', fontsize=10)
        ax3.set_ylabel('Frekans', fontsize=10)
        ax3.legend(fontsize=9)
        ax3.grid(True, alpha=0.3)
        print(f"\nBMI İstatistikleri:")
        print(f"  Boş Veri Sayısı: {df['bmi'].isnull().sum()}")
        print(f"  Min: {bmi_data.min():.2f}, Max: {bmi_data.max():.2f}")
        print(f"  Ortalama: {bmi_data.mean():.2f}, Std Dev: {bmi_data.std():.2f}")

        # 4. Case.ID Dağılımı
        ax4 = axes[1, 1]
        case_id_data = df['case.id'].dropna()
        ax4.hist(case_id_data, bins=50, color='#f39c12', alpha=0.7, edgecolor='black')
        ax4.axvline(case_id_data.mean(), color='darkred', linestyle='--', linewidth=2, label=f'Ortalama: {case_id_data.mean():.2f}')
        ax4.axvline(case_id_data.median(), color='darkgreen', linestyle='--', linewidth=2, label=f'Medyan: {case_id_data.median():.2f}')
        ax4.set_title('CASE.ID Dağılımı', fontsize=12, fontweight='bold')
        ax4.set_xlabel('Case ID', fontsize=10)
        ax4.set_ylabel('Frekans', fontsize=10)
        ax4.legend(fontsize=9)
        ax4.grid(True, alpha=0.3)
        print(f"\nCase.ID İstatistikleri:")
        print(f"  Boş Veri Sayısı: {df['case.id'].isnull().sum()}")
        print(f"  Min: {case_id_data.min():.2f}, Max: {case_id_data.max():.2f}")
        print(f"  Ortalama: {case_id_data.mean():.2f}, Std Dev: {case_id_data.std():.2f}")

        plt.tight_layout()
        plt.savefig('veri_dagilimlari.png', dpi=300, bbox_inches='tight')
        print("\n" + "="*60)
        print("Grafik başarıyla oluşturuldu: veri_dagilimlari.png")
        print("="*60)
        plt.show()
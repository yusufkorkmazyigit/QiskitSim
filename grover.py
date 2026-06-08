import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

# =========================================================================
# 1. KUANTUM DEVRESİNİN TASARLANMASI
# =========================================================================
# 2 Qubitlik bir kuantum devresi oluşturuyoruz (4 olası durum: 00, 01, 10, 11)
qc = QuantumCircuit(2)

# --- ADIM A: Süperpozisyon (Kuantum Paralelliği) ---
# Hadamard (H) kapıları ile qubitleri aynı anda hem 0 hem 1 durumuna getiriyoruz.
# Klasik bilgisayar şifreleri sırayla denerken, biz tüm ihtimalleri aynı anda yaratıyoruz.
qc.h([0, 1])
qc.barrier()  # Görsel olarak adımları ayırmak için bariyer ekliyoruz

# --- ADIM B: Oracle (Gizli Şifreyi İşaretleme) ---
# Hedef şifremiz "11". Controlled-Z (CZ) kapısı kullanarak sadece "11" 
# durumunun matematiksel işaretini (fazını) tersine çeviriyoruz (Eksiye katlıyoruz).
qc.cz(0, 1)
qc.barrier()

# --- ADIM C: Difüzyon / Genlik Yükseltme (Kuantum Filtreleme) ---
# İşareti ters dönen doğru cevabın olasılığını yukarı çekerken, yanlış cevapların olasılığını söndürürüz.
qc.h([0, 1])
qc.x([0, 1])
qc.cz(0, 1)
qc.x([0, 1])
qc.h([0, 1])
qc.barrier()

# --- ADIM D: Ölçüm ---
# Kuantum dünyasındaki sonucu gözlemlenebilir klasik verilere dönüştürüyoruz.
qc.measure_all()


# =========================================================================
# 2. SİMÜLASYON VE SONUÇLARIN GÖSTERİLMESİ
# =========================================================================
# Qiskit'in güncel AerSimulator motorunu başlatıyoruz
simulator = AerSimulator()

# Devreyi simülatörde 1024 kez test ediyoruz
result = simulator.run(qc, shots=1024).result()
counts = result.get_counts()

print("\n=========================================")
print("  KUANTUM SİBER SALDIRI SİMÜLASYONU SONUCU")
print("=========================================")
print(f"Olasılık Dağılımları: {counts}")
print("=========================================\n")

# 1. Grafik: Devrenin Şemasını Metin Olarak Terminale Basma
print("Tasarlanan Kuantum Devresi Şeması:")
print(qc.draw(output='text'))

# 2. Grafik: Sonuçları Histogram Olarak Ekrana Getirme
plot_histogram(counts)
plt.title("Grover Algoritması ile Şifre Kırma Sonucu (Hedef: 11)")
plt.show()
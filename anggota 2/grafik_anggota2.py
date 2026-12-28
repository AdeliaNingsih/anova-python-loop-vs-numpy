# Grafik statistik deskriptif (Anggota 2), langsung dari data dosen
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

df = pd.read_excel("Topik03_Numerik_Python_Data_Mahasiswa.xlsx", sheet_name="Data_Mentah")
cols = ["For_Loop_ms", "List_Comprehension_ms", "NumPy_Vectorized_ms"]
label = ["For-Loop", "List Comprehension", "NumPy"]
fig, ax = plt.subplots(3, 3, figsize=(12, 10))
for i, (c, l) in enumerate(zip(cols, label)):
    ax[0, i].boxplot(df[c]); ax[0, i].set_title(f"Boxplot {l}")
    ax[0, i].set_ylabel("Waktu (ms)"); ax[0, i].set_xticks([])
    ax[1, i].hist(df[c], bins=10, edgecolor="black"); ax[1, i].set_title(f"Histogram {l}")
    ax[1, i].set_xlabel("Waktu (ms)"); ax[1, i].set_ylabel("Frekuensi")
for a in ax[2]: a.remove()
a = fig.add_subplot(3, 1, 3)
mean = df[cols].mean()
ci = stats.t.ppf(0.975, len(df) - 1) * df[cols].sem()
a.bar(label, mean, yerr=ci, capsize=6)
a.set_title("Rata-rata waktu komputasi dengan 95% CI"); a.set_ylabel("Waktu (ms)")
for i, m in enumerate(mean): a.text(i + 0.12, m + 2, f"{m:.2f}")
plt.tight_layout(); plt.savefig("grafik_deskriptif.png", dpi=150)

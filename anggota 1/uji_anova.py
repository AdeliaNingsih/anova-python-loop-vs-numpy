# Gambar 2 (kurva F ANOVA) dan Gambar 3 (kurva q Tukey HSD)
import numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
d = pd.read_excel("Topik03_Numerik_Python_Data_Mahasiswa.xlsx", sheet_name="Data_Mentah")
a, b, c = d["For_Loop_ms"], d["List_Comprehension_ms"], d["NumPy_Vectorized_ms"]

def gambar(x, y, kritis, judul, huruf, berkas):
    plt.figure(figsize=(8, 4)); plt.plot(x, y, color="black")
    plt.fill_between(x, y, where=x >= kritis, color="red", label="Daerah tolak H0")
    plt.fill_between(x, y, where=x < kritis, color="green", alpha=0.2, label="Daerah gagal tolak H0")
    plt.axvline(kritis, color="red", ls="--")
    plt.title(judul); plt.xlabel(huruf); plt.ylabel("Densitas"); plt.ylim(0); plt.legend()
    plt.tight_layout(); plt.savefig(berkas, dpi=150); plt.close()

F = stats.f_oneway(a, b, c).statistic
Fk = stats.f.ppf(0.95, 2, 87); x = np.linspace(0, 8, 800)
gambar(x, stats.f.pdf(x, 2, 87), Fk, f"Kurva F: F hitung = {F:.2f}, F kritis = {Fk:.3f}", "F", "gambar2_kurva_F.png")

msw = (a.var() + b.var() + c.var()) / 3
q = (a.mean() - b.mean()) / np.sqrt(msw / 30)
qk = stats.studentized_range.ppf(0.95, 3, 87); x = np.linspace(0.01, 7, 250)
gambar(x, stats.studentized_range.pdf(x, 3, 87), qk,
       f"Kurva q Tukey: q hitung = {q:.2f}, q kritis = {qk:.3f}", "q", "gambar3_kurva_q.png")
print("q hitung", q, "q kritis", qk)

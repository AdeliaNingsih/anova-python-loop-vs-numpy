import numpy as np, pandas as pd, matplotlib.pyplot as plt
from scipy import stats

d = pd.read_excel("Topik03_Numerik_Python_Data_Mahasiswa.xlsx", sheet_name="Data_Mentah")
a, b, c = d["For_Loop_ms"], d["List_Comprehension_ms"], d["NumPy_Vectorized_ms"]

# Gambar 2: kurva F
F = stats.f_oneway(a, b, c).statistic
Fk = stats.f.ppf(0.95, 2, 87)
x = np.linspace(0, 8, 1000); y = stats.f.pdf(x, 2, 87)
plt.figure(figsize=(8, 4))
plt.plot(x, y, color="black")
plt.fill_between(x, y, where=x >= Fk, color="red", label="Daerah tolak H0")
plt.axvline(Fk, color="red", ls="--")
plt.title(f"Distribusi F: F hitung = {F:.2f}, F kritis = {Fk:.3f}")
plt.xlabel("F"); plt.ylabel("Densitas"); plt.legend()
plt.savefig("gambar2_kurva_F.png", dpi=150); plt.close()

# Gambar 3: kurva lonceng t
t = stats.ttest_ind(a, b, equal_var=False).statistic
va, vb = a.var()/30, b.var()/30
df = (va+vb)**2 / (va**2/29 + vb**2/29)
tk = stats.t.ppf(0.975, df)
x = np.linspace(-6, 6, 1000); y = stats.t.pdf(x, df)
plt.figure(figsize=(8, 4))
plt.plot(x, y, color="black")
plt.fill_between(x, y, where=abs(x) >= tk, color="red", label="Daerah tolak H0")
plt.title(f"Distribusi t: t hitung = {t:.2f}, t kritis = ±{tk:.3f}")
plt.xlabel("t"); plt.ylabel("Densitas"); plt.legend()
plt.savefig("gambar3_kurva_t.png", dpi=150); plt.close()
print("Selesai")
import matplotlib.pyplot as plt
import numpy as np
from input import x_kognitif, kognitif_rendah, kognitif_cukup, kognitif_sedang, kognitif_tinggi
from input import x_afektif, afektif_rendah, afektif_sedang, afektif_tinggi
from input import x_psikomotorik, psikomotorik_rendah, psikomotorik_sedang, psikomotorik_tinggi
from input import x_kelulusan, kelulusan_tidak_lulus, kelulusan_lulus_dengan_catatan, kelulusan_lulus

# === Plot 1: Kognitif ===
plt.figure(figsize=(6, 4))
plt.plot(x_kognitif, kognitif_rendah, 'red', linewidth=1.5, label='Rendah')
plt.plot(x_kognitif, kognitif_cukup, 'yellow', linewidth=1.5, label='Cukup')
plt.plot(x_kognitif, kognitif_sedang, 'blue', linewidth=1.5, label='Sedang')
plt.plot(x_kognitif, kognitif_tinggi, 'green', linewidth=1.5, label='Tinggi')
plt.title('Keanggotaan Fuzzy Kognitif')
plt.legend()
plt.grid(True, color='lightgray', linestyle='--', linewidth=0.5)
plt.tight_layout()
plt.savefig("img/fuzzy_kognitif.png", dpi=300)

# === Plot 2: Afektif ===
plt.figure(figsize=(6, 4))
plt.plot(x_afektif, afektif_rendah, 'red', linewidth=1.5, label='Rendah')
plt.plot(x_afektif, afektif_sedang, 'blue', linewidth=1.5, label='Sedang')
plt.plot(x_afektif, afektif_tinggi, 'green', linewidth=1.5, label='Tinggi')
plt.title('Keanggotaan Fuzzy Afektif')
plt.legend()
plt.grid(True, color='lightgray', linestyle='--', linewidth=0.5)
plt.tight_layout()
plt.savefig("img/fuzzy_afektif.png", dpi=300)

# === Plot 3: Psikomotorik ===
plt.figure(figsize=(6, 4))
plt.plot(x_psikomotorik, psikomotorik_rendah, 'red', linewidth=1.5, label='Rendah')
plt.plot(x_psikomotorik, psikomotorik_sedang, 'blue', linewidth=1.5, label='Sedang')
plt.plot(x_psikomotorik, psikomotorik_tinggi, 'green', linewidth=1.5, label='Tinggi')
plt.title('Keanggotaan Fuzzy Psikomotorik')
plt.legend()
plt.grid(True, color='lightgray', linestyle='--', linewidth=0.5)
plt.tight_layout()
plt.savefig("img/fuzzy_psikomotorik.png", dpi=300)

# === Plot 4: Kelulusan ===
plt.figure(figsize=(6, 4))
plt.plot(x_kelulusan, kelulusan_tidak_lulus, 'red', linewidth=1.5, label='Tidak Lulus')
plt.plot(x_kelulusan, kelulusan_lulus_dengan_catatan, 'yellow', linewidth=1.5, label='Lulus dengan Catatan')
plt.plot(x_kelulusan, kelulusan_lulus, 'green', linewidth=1.5, label='Lulus')
plt.title('Keanggotaan Fuzzy Kelulusan')
plt.legend()
plt.grid(True, color='lightgray', linestyle='--', linewidth=0.5)
plt.tight_layout()
plt.savefig("img/fuzzy_kelulusan.png", dpi=300)

print("Semua grafik disimpan:")
print("- fuzzy_kognitif.png")
print("- fuzzy_afektif.png")
print("- fuzzy_psikomotorik.png")
print("- fuzzy_kelulusan.png")

def visualisasi_rule_fuzzy_rulebase(fuzzy_mod, folder="studi_kasus"):
    import os
    import matplotlib.pyplot as plt
    import numpy as np

    os.makedirs(folder, exist_ok=True)

    xK, xA, xP, xOut = fuzzy_mod.x_kognitif, fuzzy_mod.x_afektif, fuzzy_mod.x_psikomotorik, fuzzy_mod.x_kelulusan
    mfK = [fuzzy_mod.kognitif_rendah, fuzzy_mod.kognitif_cukup, fuzzy_mod.kognitif_sedang, fuzzy_mod.kognitif_tinggi]
    mfA = [fuzzy_mod.afektif_rendah, fuzzy_mod.afektif_sedang, fuzzy_mod.afektif_tinggi]
    mfP = [fuzzy_mod.psikomotorik_rendah, fuzzy_mod.psikomotorik_sedang, fuzzy_mod.psikomotorik_tinggi]
    mfOut = [fuzzy_mod.kelulusan_tidak_lulus, fuzzy_mod.kelulusan_lulus_dengan_catatan, fuzzy_mod.kelulusan_lulus]

    strengths = np.ones(len(fuzzy_mod.output_order))  # tandai semua rule aktif
    rule_map = [{"kognitif": k, "afektif": a, "psikomotorik": p, "output": o, "strength": s}
                for (k,a,p,o), s in zip(fuzzy_mod.output_order, strengths)]

    n_rules = len(rule_map)
    fig, axs = plt.subplots(n_rules, 4, figsize=(14, n_rules*0.5))
    if n_rules == 1:
        axs = np.array([axs])

    for i, rule in enumerate(rule_map):
        k_idx, a_idx, p_idx, o_idx = rule["kognitif"], rule["afektif"], rule["psikomotorik"], rule["output"]

        axs[i, 0].text(-0.15, 0.5, f"RULE {i+1}", transform=axs[i, 0].transAxes,
                       fontsize=8, fontweight='bold', va='center', ha='right')

        # Kognitif
        for idx, mf in enumerate(mfK):
            axs[i, 0].plot(xK, mf, alpha=0.3)
            if idx == k_idx:
                axs[i, 0].fill_between(xK, 0, mf, color='yellow', alpha=0.5)
        axs[i, 0].set_ylim(0,1)

        # Afektif
        for idx, mf in enumerate(mfA):
            axs[i, 1].plot(xA, mf, alpha=0.3)
            if idx == a_idx:
                axs[i, 1].fill_between(xA, 0, mf, color='yellow', alpha=0.5)
        axs[i, 1].set_ylim(0,1)

        # Psikomotorik
        for idx, mf in enumerate(mfP):
            axs[i, 2].plot(xP, mf, alpha=0.3)
            if idx == p_idx:
                axs[i, 2].fill_between(xP, 0, mf, color='yellow', alpha=0.5)
        axs[i, 2].set_ylim(0,1)

        # Output
        for idx, mf in enumerate(mfOut):
            axs[i, 3].plot(xOut, mf, alpha=0.3)
            if idx == o_idx:
                axs[i, 3].fill_between(xOut, 0, mf, color='yellow', alpha=0.5)
        axs[i, 3].set_ylim(0,1)

        # Hilangkan tick
        for j in range(4):
            axs[i,j].set_xticks([])
            axs[i,j].set_yticks([])

    plt.subplots_adjust(top=0.95, bottom=0.02, left=0.02, right=0.98, hspace=0.2, wspace=0.2)
    plt.savefig(os.path.join(folder, "rulebase_only.png"), dpi=300)
    plt.close()
    print(f"✅ Visualisasi rule base tersimpan di {folder}/rulebase_only.png")

import input as fuzzy_mod
visualisasi_rule_fuzzy_rulebase(fuzzy_mod)
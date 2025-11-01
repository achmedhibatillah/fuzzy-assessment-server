import numpy as np
import matplotlib.pyplot as plt
import os
import input as fuzzy_mod  # alias untuk seluruh modul input.py
from input import fuzzy_mamdani  # khusus fungsi utama

# Pastikan folder output ada
os.makedirs("studi_kasus", exist_ok=True)

# Input nilai siswa
nK, nA, nP = 79, 8, 7
crisp, keputusan = fuzzy_mamdani(nK, nA, nP)

# --- FUZZIFIKASI VISUALISASI ---
fig, axs = plt.subplots(3, 1, figsize=(10, 10))

# 1. Kognitif
axs[0].plot(fuzzy_mod.x_kognitif, fuzzy_mod.kognitif_rendah, 'r', label='Rendah')
axs[0].plot(fuzzy_mod.x_kognitif, fuzzy_mod.kognitif_cukup, 'orange', label='Cukup')
axs[0].plot(fuzzy_mod.x_kognitif, fuzzy_mod.kognitif_sedang, 'g', label='Sedang')
axs[0].plot(fuzzy_mod.x_kognitif, fuzzy_mod.kognitif_tinggi, 'b', label='Tinggi')
axs[0].axvline(x=nK, color='k', linestyle='--')
axs[0].set_title(f'Fuzzifikasi Nilai Kognitif ({nK})')
axs[0].legend()

# 2. Afektif
axs[1].plot(fuzzy_mod.x_afektif, fuzzy_mod.afektif_rendah, 'r', label='Rendah')
axs[1].plot(fuzzy_mod.x_afektif, fuzzy_mod.afektif_sedang, 'g', label='Sedang')
axs[1].plot(fuzzy_mod.x_afektif, fuzzy_mod.afektif_tinggi, 'b', label='Tinggi')
axs[1].axvline(x=nA, color='k', linestyle='--')
axs[1].set_title(f'Fuzzifikasi Nilai Afektif ({nA})')
axs[1].legend()

# 3. Psikomotorik
axs[2].plot(fuzzy_mod.x_psikomotorik, fuzzy_mod.psikomotorik_rendah, 'r', label='Rendah')
axs[2].plot(fuzzy_mod.x_psikomotorik, fuzzy_mod.psikomotorik_sedang, 'g', label='Sedang')
axs[2].plot(fuzzy_mod.x_psikomotorik, fuzzy_mod.psikomotorik_tinggi, 'b', label='Tinggi')
axs[2].axvline(x=nP, color='k', linestyle='--')
axs[2].set_title(f'Fuzzifikasi Nilai Psikomotorik ({nP})')
axs[2].legend()

plt.tight_layout()
plt.savefig("studi_kasus/fuzzifikasi_input.png", dpi=300)
plt.close()

# --- RULE BASE VISUALISASI ---
rules = fuzzy_mod.aturanFuzzy(
    fuzzy_mod.fungsiKeanggotaan_kognitif(nK),
    fuzzy_mod.fungsiKeanggotaan_afektif(nA),
    fuzzy_mod.fungsiKeanggotaan_psikomotorik(nP)
)

n_rules = len(rules)
cols = 4
rows = int(np.ceil(n_rules / cols))
fig, axs = plt.subplots(rows, cols, figsize=(16, rows * 2.5))
axs = axs.flatten()

for i, r in enumerate(rules):
    y = np.fmin(r, fuzzy_mod.kelulusan_lulus)
    axs[i].plot(fuzzy_mod.x_kelulusan, y, color='gray')
    axs[i].set_title(f'Rule {i+1}', fontsize=9)
    axs[i].set_ylim(0, 1)
    axs[i].set_xticks([])
    axs[i].set_yticks([])

for i in range(n_rules, len(axs)):
    axs[i].axis('off')

plt.suptitle("Visualisasi Fungsi Implikasi Tiap Rule", fontsize=14)
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("studi_kasus/rule_visualisasi.png", dpi=300)
plt.close()

# --- AGREGASI & DEFUZZIFIKASI ---
hasil_agregasi = fuzzy_mod.agregasi(
    fuzzy_mod.fungsiKeanggotaan_kognitif(nK),
    fuzzy_mod.fungsiKeanggotaan_afektif(nA),
    fuzzy_mod.fungsiKeanggotaan_psikomotorik(nP)
)

plt.figure(figsize=(10, 5))
plt.plot(fuzzy_mod.x_kelulusan, fuzzy_mod.kelulusan_tidak_lulus, 'r', label='Tidak Lulus')
plt.plot(fuzzy_mod.x_kelulusan, fuzzy_mod.kelulusan_lulus_dengan_catatan, 'orange', label='Lulus dgn Catatan')
plt.plot(fuzzy_mod.x_kelulusan, fuzzy_mod.kelulusan_lulus, 'g', label='Lulus')
plt.fill_between(fuzzy_mod.x_kelulusan, 0, hasil_agregasi, color='gray', alpha=0.4)
plt.axvline(x=crisp, color='b', linestyle='--', linewidth=1.5)
plt.title(f'Agregasi dan Defuzzifikasi (Centroid = {crisp:.2f})\nKeputusan: {keputusan}')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("studi_kasus/defuzzifikasi.png", dpi=300)
plt.close()

print("✅ Semua visualisasi telah disimpan di folder 'studi_kasus/'")



import matplotlib.pyplot as plt
import numpy as np
import os

def visualisasi_rule_fuzzy(nK, nA, nP, fuzzy_mod, folder="studi_kasus"):
    os.makedirs(folder, exist_ok=True)

    # Domain dan fungsi keanggotaan dari input.py
    xK, xA, xP, xOut = (
        fuzzy_mod.x_kognitif,
        fuzzy_mod.x_afektif,
        fuzzy_mod.x_psikomotorik,
        fuzzy_mod.x_kelulusan,
    )
    mfK = [
        fuzzy_mod.kognitif_rendah,
        fuzzy_mod.kognitif_cukup,
        fuzzy_mod.kognitif_sedang,
        fuzzy_mod.kognitif_tinggi,
    ]
    mfA = [
        fuzzy_mod.afektif_rendah,
        fuzzy_mod.afektif_sedang,
        fuzzy_mod.afektif_tinggi,
    ]
    mfP = [
        fuzzy_mod.psikomotorik_rendah,
        fuzzy_mod.psikomotorik_sedang,
        fuzzy_mod.psikomotorik_tinggi,
    ]
    mfOut = [
        fuzzy_mod.kelulusan_tidak_lulus,
        fuzzy_mod.kelulusan_lulus_dengan_catatan,
        fuzzy_mod.kelulusan_lulus,
    ]

    # Fuzzifikasi nilai input
    µK = fuzzy_mod.fungsiKeanggotaan_kognitif(nK)
    µA = fuzzy_mod.fungsiKeanggotaan_afektif(nA)
    µP = fuzzy_mod.fungsiKeanggotaan_psikomotorik(nP)

    # Ambil semua rule (36 nilai strength)
    strengths = fuzzy_mod.aturanFuzzy(µK, µA, µP)

    # Definisikan struktur indeks rule sesuai urutan di input.py
    rule_map = []
    # urutan kombinasi (kognitif, afektif, psikomotorik, output_idx)
    # sesuai 9 rule per level kognitif × 4 level
    output_order = [
        # --- Kognitif Rendah ---
        [0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 2, 0],
        [0, 1, 0, 0], [0, 1, 1, 0], [0, 1, 2, 1],
        [0, 2, 0, 1], [0, 2, 1, 1], [0, 2, 2, 1],
        # --- Kognitif Cukup ---
        [1, 0, 0, 0], [1, 0, 1, 1], [1, 0, 2, 1],
        [1, 1, 0, 1], [1, 1, 1, 1], [1, 1, 2, 2],
        [1, 2, 0, 1], [1, 2, 1, 2], [1, 2, 2, 2],
        # --- Kognitif Sedang ---
        [2, 0, 0, 0], [2, 0, 1, 1], [2, 0, 2, 2],
        [2, 1, 0, 1], [2, 1, 1, 2], [2, 1, 2, 2],
        [2, 2, 0, 2], [2, 2, 1, 2], [2, 2, 2, 2],
        # --- Kognitif Tinggi ---
        [3, 0, 0, 2], [3, 0, 1, 2], [3, 0, 2, 2],
        [3, 1, 0, 2], [3, 1, 1, 2], [3, 1, 2, 2],
        [3, 2, 0, 2], [3, 2, 1, 2], [3, 2, 2, 2],
    ]
    for i, s in enumerate(strengths):
        k, a, p, o = output_order[i]
        rule_map.append({
            "kognitif": k,
            "afektif": a,
            "psikomotorik": p,
            "output": o,
            "strength": s
        })

    n_rules = len(rule_map)
    fig, axs = plt.subplots(n_rules, 4, figsize=(14, n_rules * 0.5))
    if n_rules == 1:
        axs = np.array([axs])
    plt.subplots_adjust(hspace=0.5)

    for i, rule in enumerate(rule_map):
        k_idx, a_idx, p_idx, o_idx, strength = (
            rule["kognitif"],
            rule["afektif"],
            rule["psikomotorik"],
            rule["output"],
            rule["strength"],
        )

        axs[i, 0].text(-0.15, 0.5, f"RULE {i+1}", transform=axs[i, 0].transAxes,
               fontsize=8, fontweight='bold', va='center', ha='right')
        
        # --- 1. Kognitif ---
        for idx, (mf, color) in enumerate(zip(mfK, ['r', 'orange', 'g', 'b'])):
            axs[i, 0].plot(xK, mf, color=color, alpha=0.3)
            if idx == k_idx:
                axs[i, 0].fill_between(xK, 0, mf, color='yellow', alpha=0.5)
        axs[i, 0].axvline(x=nK, color='k', linestyle='--', linewidth=1)
        axs[i, 0].set_ylim(0, 1)

        # --- 2. Afektif ---
        for idx, (mf, color) in enumerate(zip(mfA, ['r', 'g', 'b'])):
            axs[i, 1].plot(xA, mf, color=color, alpha=0.3)
            if idx == a_idx:
                axs[i, 1].fill_between(xA, 0, mf, color='yellow', alpha=0.5)
        axs[i, 1].axvline(x=nA, color='k', linestyle='--', linewidth=1)
        axs[i, 1].set_ylim(0, 1)

        # --- 3. Psikomotorik ---
        for idx, (mf, color) in enumerate(zip(mfP, ['r', 'g', 'b'])):
            axs[i, 2].plot(xP, mf, color=color, alpha=0.3)
            if idx == p_idx:
                axs[i, 2].fill_between(xP, 0, mf, color='yellow', alpha=0.5)
        axs[i, 2].axvline(x=nP, color='k', linestyle='--', linewidth=1)
        axs[i, 2].set_ylim(0, 1)

        # --- 4. Output ---
        # --- 4. Output ---
        for idx, (mf, color) in enumerate(zip(mfOut, ['r', 'orange', 'g'])):
            # Sorot seluruh kurva output terpilih
            if idx == o_idx:
                axs[i, 3].fill_between(xOut, 0, mf, color='yellow', alpha=0.3)  # warna kuning seluruh linguistik
            axs[i, 3].plot(xOut, mf, color=color, alpha=0.3)
            # Sorot area rule dengan strength
            if idx == o_idx:
                y_imp = np.fmin(strength, mf)
                axs[i, 3].fill_between(xOut, 0, y_imp, color='yellow', alpha=0.6)
                axs[i, 3].axhline(y=strength, color='k', linestyle='--', linewidth=0.8)


        for j in range(4):
            axs[i, j].set_xticks([])
            axs[i, j].set_yticks([])

    
    plt.subplots_adjust(
        top=0.98,      # dekat tepi atas
        bottom=0.02,   # rapat ke bawah
        left=0.02,     # rapat ke kiri
        right=0.98,    # rapat ke kanan
        hspace=0.3,    # jarak antar baris
        wspace=0.2     # jarak antar kolom
    )

    plt.savefig(os.path.join(folder, "rule_fuzzy_detail.png"), dpi=300)
    plt.close()

    print(f"✅ Visualisasi rule fuzzy tersimpan di {folder}/rule_fuzzy_detail.png")

visualisasi_rule_fuzzy(79, 8, 7, fuzzy_mod)
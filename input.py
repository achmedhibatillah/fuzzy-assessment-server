import numpy as np
import skfuzzy as fuzz

# --- Domain ---
x_kognitif = np.arange(0, 101, 1)
x_afektif = np.arange(0, 11, 1)
x_psikomotorik = np.arange(0, 11, 1)
x_kelulusan = np.arange(0, 101, 1)

# --- Fungsi Keanggotaan ---
# Kognitif (tetap 0-100)
kognitif_rendah = fuzz.trimf(x_kognitif, [0, 0, 59])
kognitif_cukup = fuzz.trimf(x_kognitif, [51, 60, 69])
kognitif_sedang = fuzz.trimf(x_kognitif, [61, 70, 79])
kognitif_tinggi = fuzz.trimf(x_kognitif, [71, 100, 100])

# Afektif (skala 1-10)
afektif_rendah = fuzz.trapmf(x_afektif, [0, 0, 2, 4])
afektif_sedang = fuzz.trimf(x_afektif, [3, 5, 7])
afektif_tinggi = fuzz.trapmf(x_afektif, [6, 8, 10, 10])

# Psikomotorik (skala 1-10)
psikomotorik_rendah = fuzz.trapmf(x_psikomotorik, [0, 0, 2, 4])
psikomotorik_sedang = fuzz.trimf(x_psikomotorik, [3, 5, 7])
psikomotorik_tinggi = fuzz.trapmf(x_psikomotorik, [6, 8, 10, 10])

# Kelulusan (output diskrit)
kelulusan_tidak_lulus = fuzz.trimf(x_kelulusan, [0, 0, 60])
kelulusan_lulus_dengan_catatan = fuzz.trimf(x_kelulusan, [40, 60, 80])
kelulusan_lulus = fuzz.trimf(x_kelulusan, [60, 100, 100])

# --- Fuzzifikasi ---
def fungsiKeanggotaan_kognitif(nilai):
    rendah = fuzz.interp_membership(x_kognitif, kognitif_rendah, nilai)
    cukup = fuzz.interp_membership(x_kognitif, kognitif_cukup, nilai)
    sedang = fuzz.interp_membership(x_kognitif, kognitif_sedang, nilai)
    tinggi = fuzz.interp_membership(x_kognitif, kognitif_tinggi, nilai)
    return rendah, cukup, sedang, tinggi

def fungsiKeanggotaan_afektif(nilai):
    rendah = fuzz.interp_membership(x_afektif, afektif_rendah, nilai)
    sedang = fuzz.interp_membership(x_afektif, afektif_sedang, nilai)
    tinggi = fuzz.interp_membership(x_afektif, afektif_tinggi, nilai)
    return rendah, sedang, tinggi

def fungsiKeanggotaan_psikomotorik(nilai):
    rendah = fuzz.interp_membership(x_psikomotorik, psikomotorik_rendah, nilai)
    sedang = fuzz.interp_membership(x_psikomotorik, psikomotorik_sedang, nilai)
    tinggi = fuzz.interp_membership(x_psikomotorik, psikomotorik_tinggi, nilai)
    return rendah, sedang, tinggi

def fuzzifikasi(kognitif, afektif, psikomotorik):
    return (
        fungsiKeanggotaan_kognitif(kognitif),
        fungsiKeanggotaan_afektif(afektif),
        fungsiKeanggotaan_psikomotorik(psikomotorik)
    )

# --- Aturan Fuzzy (contoh sederhana, bisa disesuaikan) ---
def aturanFuzzy(kognitif, afektif, psikomotorik):
    KgR, KgC, KgS, KgT = kognitif
    AfR, AfS, AfT = afektif
    PsR, PsS, PsT = psikomotorik

    rules = []

    # --- Kognitif Rendah ---
    # IF Kognitif is Rendah AND Afektif is Rendah AND Psikomotorik is Rendah THEN Tidak Lulus
    r0 = np.fmin(np.fmin(KgR, AfR), PsR)
    # IF Kognitif is Rendah AND Afektif is Rendah AND Psikomotorik is Sedang THEN Tidak Lulus
    r1 = np.fmin(np.fmin(KgR, AfR), PsS)
    # IF Kognitif is Rendah AND Afektif is Rendah AND Psikomotorik is Tinggi THEN Tidak Lulus
    r2 = np.fmin(np.fmin(KgR, AfR), PsT)
    # IF Kognitif is Rendah AND Afektif is Sedang AND Psikomotorik is Rendah THEN Tidak Lulus
    r3 = np.fmin(np.fmin(KgR, AfS), PsR)
    # IF Kognitif is Rendah AND Afektif is Sedang AND Psikomotorik is Sedang THEN Tidak Lulus
    r4 = np.fmin(np.fmin(KgR, AfS), PsS)
    # IF Kognitif is Rendah AND Afektif is Sedang AND Psikomotorik is Tinggi THEN Lulus dengan Catatan
    r5 = np.fmin(np.fmin(KgR, AfS), PsT)
    # IF Kognitif is Rendah AND Afektif is Tinggi AND Psikomotorik is Rendah THEN Lulus dengan Catatan
    r6 = np.fmin(np.fmin(KgR, AfT), PsR)
    # IF Kognitif is Rendah AND Afektif is Tinggi AND Psikomotorik is Sedang THEN Lulus dengan Catatan
    r7 = np.fmin(np.fmin(KgR, AfT), PsS)
    # IF Kognitif is Rendah AND Afektif is Tinggi AND Psikomotorik is Tinggi THEN Lulus dengan Catatan
    r8 = np.fmin(np.fmin(KgR, AfT), PsT)

    # --- Kognitif Cukup ---
    # IF Kognitif is Cukup AND Afektif is Rendah AND Psikomotorik is Rendah THEN Tidak Lulus
    r9 = np.fmin(np.fmin(KgC, AfR), PsR)
    # IF Kognitif is Cukup AND Afektif is Rendah AND Psikomotorik is Sedang THEN Lulus dengan Catatan
    r10 = np.fmin(np.fmin(KgC, AfR), PsS)
    # IF Kognitif is Cukup AND Afektif is Rendah AND Psikomotorik is Tinggi THEN Lulus dengan Catatan
    r11 = np.fmin(np.fmin(KgC, AfR), PsT)
    # IF Kognitif is Cukup AND Afektif is Sedang AND Psikomotorik is Rendah THEN Lulus dengan Catatan
    r12 = np.fmin(np.fmin(KgC, AfS), PsR)
    # IF Kognitif is Cukup AND Afektif is Sedang AND Psikomotorik is Sedang THEN Lulus dengan Catatan
    r13 = np.fmin(np.fmin(KgC, AfS), PsS)
    # IF Kognitif is Cukup AND Afektif is Sedang AND Psikomotorik is Tinggi THEN Lulus
    r14 = np.fmin(np.fmin(KgC, AfS), PsT)
    # IF Kognitif is Cukup AND Afektif is Tinggi AND Psikomotorik is Rendah THEN Lulus dengan Catatan
    r15 = np.fmin(np.fmin(KgC, AfT), PsR)
    # IF Kognitif is Cukup AND Afektif is Tinggi AND Psikomotorik is Sedang THEN Lulus
    r16 = np.fmin(np.fmin(KgC, AfT), PsS)
    # IF Kognitif is Cukup AND Afektif is Tinggi AND Psikomotorik is Tinggi THEN Lulus
    r17 = np.fmin(np.fmin(KgC, AfT), PsT)

    # --- Kognitif is Sedang ---
    # IF Kognitif is Sedang AND Afektif is Rendah AND Psikomotorik is Rendah THEN Tidak Lulus
    r18 = np.fmin(np.fmin(KgS, AfR), PsR)
    # IF Kognitif is Sedang AND Afektif is Rendah AND Psikomotorik is Sedang THEN Lulus dengan Catatan
    r19 = np.fmin(np.fmin(KgS, AfR), PsS)
    # IF Kognitif is Sedang AND Afektif is Rendah AND Psikomotorik is Tinggi THEN Lulus
    r20 = np.fmin(np.fmin(KgS, AfR), PsT)
    # IF Kognitif is Sedang AND Afektif is Sedang AND Psikomotorik is Rendah THEN Lulus dengan Catatan
    r21 = np.fmin(np.fmin(KgS, AfS), PsR)
    # IF Kognitif is Sedang AND Afektif is Sedang AND Psikomotorik is Sedang THEN Lulus
    r22 = np.fmin(np.fmin(KgS, AfS), PsS)
    # IF Kognitif is Sedang AND Afektif is Sedang AND Psikomotorik is Tinggi THEN Lulus
    r23 = np.fmin(np.fmin(KgS, AfS), PsT)
    # IF Kognitif is Sedang AND Afektif is Tinggi AND Psikomotorik is Rendah THEN Lulus
    r24 = np.fmin(np.fmin(KgS, AfT), PsR)
    # IF Kognitif is Sedang AND Afektif is Tinggi AND Psikomotorik is Sedang THEN Lulus
    r25 = np.fmin(np.fmin(KgS, AfT), PsS)
    # IF Kognitif is Sedang AND Afektif is Tinggi AND Psikomotorik is Tinggi THEN Lulus
    r26 = np.fmin(np.fmin(KgS, AfT), PsT)

    # --- Kognitif is Tinggi ---
    # IF Kognitif is Tinggi AND Afektif is Rendah AND Psikomotorik is Rendah THEN Lulus
    r27 = np.fmin(np.fmin(KgT, AfR), PsR)
    # IF Kognitif is Tinggi AND Afektif is Rendah AND Psikomotorik is Sedang THEN Lulus
    r28 = np.fmin(np.fmin(KgT, AfR), PsS)
    # IF Kognitif is Tinggi AND Afektif is Rendah AND Psikomotorik is Tinggi THEN Lulus
    r29 = np.fmin(np.fmin(KgT, AfR), PsT)
    # IF Kognitif is Tinggi AND Afektif is Sedang AND Psikomotorik is Rendah THEN Lulus
    r30 = np.fmin(np.fmin(KgT, AfS), PsR)
    # IF Kognitif is Tinggi AND Afektif is Sedang AND Psikomotorik is Sedang THEN Lulus
    r31 = np.fmin(np.fmin(KgT, AfS), PsS)
    # IF Kognitif is Tinggi AND Afektif is Sedang AND Psikomotorik is Tinggi THEN Lulus
    r32 = np.fmin(np.fmin(KgT, AfS), PsT)
    # IF Kognitif is Tinggi AND Afektif is Tinggi AND Psikomotorik is Rendah THEN Lulus
    r33 = np.fmin(np.fmin(KgT, AfT), PsR)
    # IF Kognitif is Tinggi AND Afektif is Tinggi AND Psikomotorik is Sedang THEN Lulus
    r34 = np.fmin(np.fmin(KgT, AfT), PsS)
    # IF Kognitif is Tinggi AND Afektif is Tinggi AND Psikomotorik is Tinggi THEN Lulus
    r35 = np.fmin(np.fmin(KgT, AfT), PsT)

    rules.extend([
        r0, r1, r2, r3, r4, r5, r6, r7, r8,
        r9, r10, r11, r12, r13, r14, r15, r16, r17,
        r18, r19, r20, r21, r22, r23, r24, r25, r26,
        r27, r28, r29, r30, r31, r32, r33, r34, r35
    ])

    return rules

# --- Agregasi ---
def agregasi(kognitif, afektif, psikomotorik):
    rules = aturanFuzzy(kognitif, afektif, psikomotorik)

    # --- Agregasi berdasarkan kategori ---
    # Tidak Lulus
    tidak_lulus = np.fmax.reduce([
        rules[0], rules[1], rules[2], rules[3], rules[4],
        rules[9], rules[18]
    ])

    # Lulus dengan Catatan
    lulus_catatan = np.fmax.reduce([
        rules[8],
        rules[5], rules[6], rules[7],
        rules[10], rules[11], rules[12], rules[13],
        rules[20], rules[21]
    ])

    # Lulus
    lulus = np.fmax.reduce([
        rules[14], rules[15], rules[16], rules[17],
        rules[19], rules[22], rules[23], rules[24],
        rules[25], rules[26], rules[27], rules[28],
        rules[29], rules[30], rules[31], rules[32],
        rules[33], rules[34], rules[35]
    ])

    # Clip dengan fungsi keanggotaan output
    aktif_tidak_lulus = np.fmin(tidak_lulus, kelulusan_tidak_lulus)
    aktif_lulus_catatan = np.fmin(lulus_catatan, kelulusan_lulus_dengan_catatan)
    aktif_lulus = np.fmin(lulus, kelulusan_lulus)

    # Gabungkan semua kategori
    hasil_agregrasi = np.fmax.reduce([aktif_tidak_lulus, aktif_lulus_catatan, aktif_lulus])
    return hasil_agregrasi


# --- Defuzzifikasi ---
def defuzzifikasi(hasil_agregrasi):
    return fuzz.defuzz(x_kelulusan, hasil_agregrasi, 'centroid')

# --- Fuzzy Mamdani ---
def fuzzy_mamdani(nK, nA, nP):
    kognitif, afektif, psikomotorik = fuzzifikasi(nK, nA, nP)
    hasil = agregasi(kognitif, afektif, psikomotorik)
    crisp = defuzzifikasi(hasil)

    μ_tidak_lulus = fuzz.interp_membership(x_kelulusan, kelulusan_tidak_lulus, crisp)
    μ_catatan = fuzz.interp_membership(x_kelulusan, kelulusan_lulus_dengan_catatan, crisp)
    μ_lulus = fuzz.interp_membership(x_kelulusan, kelulusan_lulus, crisp)

    print(f"Kognitif     : {nK:.2f} | Rendah: {kognitif[0]:.2f} | Cukup: {kognitif[1]:.2f} | Sedang: {kognitif[2]:.2f} | Tinggi: {kognitif[3]:.2f}")
    print(f"Afektif      : {nA:.2f} | Rendah: {afektif[0]:.2f} | Sedang: {afektif[1]:.2f} | Tinggi: {afektif[2]:.2f}")
    print(f"Psikomotorik : {nP:.2f} | Rendah: {psikomotorik[0]:.2f} | Sedang: {psikomotorik[1]:.2f} | Tinggi: {psikomotorik[2]:.2f}")
    print(f"Crips Output : {crisp:.2f}")
    print(f"Tidak Lulus: {μ_tidak_lulus:.2f} | Catatan: {μ_catatan:.2f} | Lulus: {μ_lulus:.2f}\n")

    if μ_lulus > μ_catatan and μ_lulus > μ_tidak_lulus:
        keputusan = "LULUS"
    elif μ_catatan > μ_tidak_lulus:
        keputusan = "LULUS DENGAN CATATAN"
    else:
        keputusan = "TIDAK LULUS"

    return crisp, keputusan

# input.py (di bagian bawah atau di tempat yang sesuai)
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

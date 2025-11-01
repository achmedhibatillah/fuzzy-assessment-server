import pandas as pd
from input import fuzzy_mamdani

df = pd.read_excel("Nilai_Per_Mapel_Timpang_Int.xlsx")

mapel_list = sorted(set([
    c.split("_")[0]
    for c in df.columns
    if "_Kognitif" in c
]))

print("Mata pelajaran:", mapel_list)

hasil_data = []

for _, row in df.iterrows():
    hasil_row = {"NIS": row["NIS"], "Ranking": row["Ranking"]}

    for m in mapel_list:
        kognitif = row[f"{m}_Kognitif"]
        afektif = row[f"{m}_Afektif"]
        psikomotorik = row[f"{m}_Psikomotorik"]

        crisp, keputusan = fuzzy_mamdani(kognitif, afektif, psikomotorik)

        hasil_row[f"{m}_Crisp"] = round(crisp, 2)
        hasil_row[f"{m}_Keputusan"] = keputusan

    hasil_data.append(hasil_row)

df_hasil = pd.DataFrame(hasil_data)
output_path = "Hasil_Fuzzy_Semua_Mapel.xlsx"
df_hasil.to_excel(output_path, index=False)

print(f"\nTersimpan : '{output_path}'")
print(df_hasil.head(5))

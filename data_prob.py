import pandas as pd
import numpy as np

file_path = "fix_6a.xlsx"
df_raw = pd.read_excel(file_path, header=None)

row_start = 6
row_end = 29
col_nis = 1
col_pengetahuan = (4, 19)
col_keterampilan = (22, 37)

header_pengetahuan = df_raw.iloc[5, col_pengetahuan[0]:col_pengetahuan[1]].tolist()
header_keterampilan = df_raw.iloc[5, col_keterampilan[0]:col_keterampilan[1]].tolist()

nis_list = df_raw.iloc[row_start:row_end, col_nis].tolist()
nilai_pengetahuan = df_raw.iloc[row_start:row_end, col_pengetahuan[0]:col_pengetahuan[1]].values.tolist()
nilai_keterampilan = df_raw.iloc[row_start:row_end, col_keterampilan[0]:col_keterampilan[1]].values.tolist()

data = []
for i, nis in enumerate(nis_list):
    row = {"NIS": nis}
    for j, pel in enumerate(header_pengetahuan):
        row[f"{pel}_Pengetahuan"] = nilai_pengetahuan[i][j]
    for j, pel in enumerate(header_keterampilan):
        row[f"{pel}_Keterampilan"] = nilai_keterampilan[i][j]
    data.append(row)

df = pd.DataFrame(data)

cols_nilai = [c for c in df.columns if "_Pengetahuan" in c or "_Keterampilan" in c]
df["RataRata"] = df[cols_nilai].mean(axis=1)
df["Ranking"] = df["RataRata"].rank(ascending=False, method="min").astype(int)

mapel_names = [c.replace("_Pengetahuan", "") for c in df.columns if "_Pengetahuan" in c]
max_rank = df["Ranking"].max()


def gen_kognitif(rank):
    rank_factor = 1 - (rank - 1) / (max_rank - 1)
    base = 60 + 40 * rank_factor
    val = np.random.normal(base, 2.5)
    return int(np.clip(val, 55, 100))

def gen_afektif(rank):
    rank_factor = 1 - (rank - 1) / (max_rank - 1)
    base = 6 + 4 * rank_factor
    val = np.random.normal(base, 0.35)
    return int(np.clip(val, 6, 10))

def gen_psikomotorik(rank):
    rank_factor = 1 - (rank - 1) / (max_rank - 1)
    base = 3 + 7 * rank_factor
    val = np.random.normal(base, 0.7)
    return int(np.clip(val, 1, 10))

result = pd.DataFrame()
result["NIS"] = df["NIS"]
result["Ranking"] = df["Ranking"]

for m in mapel_names:
    result[f"{m}_Kognitif"] = df["Ranking"].apply(gen_kognitif)
    result[f"{m}_Afektif"] = df["Ranking"].apply(gen_afektif)
    result[f"{m}_Psikomotorik"] = df["Ranking"].apply(gen_psikomotorik)

result.to_excel("Nilai_Per_Mapel_Timpang_Int.xlsx", index=False)
print(result.head(10))
print("\nTersimpan : 'Nilai_Per_Mapel_Timpang_Int.xlsx'")

import pandas as pd
from chembl_webresource_client.new_client import new_client

# Đọc file
df = pd.read_excel("Bioactivity_3G.xlsx")

# Tạo 2 cột trống
df["Mechanism"] = ""
df["Study Type"] = ""

molecule = new_client.molecule

for i, row in df.iterrows():
    try:
        smiles = row["SMILES"]
        result = molecule.filter(molecule_structures__canonical_smiles=smiles).only(
            "molecule_chembl_id", "molecule_properties", "molecule_type", "mechanism_of_action", "molecule_structures"
        )
        if result:
            mol = result[0]
            df.at[i, "Mechanism"] = mol.get("mechanism_of_action", "")
            df.at[i, "Study Type"] = mol.get("molecule_type", "")
    except Exception as e:
        print(f"❌ Error at row {i}: {e}")

# Lưu kết quả
df.to_excel("Bioactivity_3G_output.xlsx", index=False)
print("✅ File đã được lưu thành công: Bioactivity_3G_output.xlsx")

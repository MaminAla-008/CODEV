
import pandas as pd

def clean_reports(file_path):
    # Charger les signalements
    df = pd.read_csv(file_path)

    # Supprimer les lignes vides
    df = df.dropna(subset=[
        "damage_type",
        "people_affected",
        "urgent_needs",
        "road_blocked"
    ])

    # Vérifier les valeurs numériques
    df["people_affected"] = pd.to_numeric(
        df["people_affected"], errors="coerce"
    )

    df = df.dropna(subset=["people_affected"])

    # Corriger les valeurs impossibles
    df = df[df["people_affected"] >= 0]

    # Normaliser les valeurs booléennes
    for column in ["urgent_needs", "road_blocked"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=["urgent_needs", "road_blocked"])

    # Garder uniquement 0 ou 1
    df = df[
        df["urgent_needs"].isin([0, 1])
        & df["road_blocked"].isin([0, 1])
    ]

    return df.reset_index(drop=True)

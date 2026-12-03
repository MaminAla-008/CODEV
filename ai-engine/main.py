
from pathlib import Path

from preprocessing.clean_data import clean_reports
from predictions.analyze import analyze_reports, save_results


BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "datasets" / "sample_reports.csv"
OUTPUT_PATH = BASE_DIR / "predictions" / "results.json"


def main():
    print("=== CYCLONE PREVENTION AI ENGINE ===")

    # Vérifier le fichier source
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset introuvable : {DATA_PATH}")

    # Nettoyer les données
    data = clean_reports(DATA_PATH)

    # Analyser les signalements
    results = analyze_reports(data)

    # Enregistrer les résultats
    save_results(results, OUTPUT_PATH)

    print(f"Signalements analysés : {results['total_reports']}")
    print(f"Résultats : {OUTPUT_PATH}")
    print("Analyse terminée !")


if __name__ == "__main__":
    main()

"""
End-to-End Sales & Business Performance Analysis Pipeline
-------------------------------------------------------
Runs:
  1. Synthetic raw dataset generation (data/generate_dataset.py)
  2. Data cleaning, NumPy/Pandas feature engineering, Star Schema & SQLite ETL (01_data_cleaning.py)
  3. SQL business analytics queries & CSV exports (02_sql_analysis.py)
  4. Matplotlib & Seaborn EDA visualizations (03_eda_visualizations.py)
  5. Formatted multi-sheet Executive Excel Workbook generation (04_excel_report_generator.py)
  6. Standalone offline Interactive BI Dashboard HTML generation (05_interactive_dashboard.py)
  7. Power BI Project (.pbip + TMDL + PBIR) 3-page dashboard generation (06_powerbi_pbip_generator.py)
"""

import importlib.util
from pathlib import Path
import sys


BASE_DIR = Path(__file__).resolve().parent


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def main() -> None:
    print("=" * 65)
    print("  SALES & BUSINESS PERFORMANCE ANALYSIS — FULL PIPELINE")
    print("=" * 65)

    steps = [
        ("1/7 Generating raw dataset", BASE_DIR / "data" / "generate_dataset.py"),
        ("2/7 Cleaning data & building SQLite + Power BI Star Schema", BASE_DIR / "src" / "01_data_cleaning.py"),
        ("3/7 Executing SQL business performance queries", BASE_DIR / "src" / "02_sql_analysis.py"),
        ("4/7 Generating Matplotlib & Seaborn EDA charts", BASE_DIR / "src" / "03_eda_visualizations.py"),
        ("5/7 Building formatted Executive Excel Report", BASE_DIR / "src" / "04_excel_report_generator.py"),
        ("6/7 Generating offline Interactive BI Dashboard (HTML)", BASE_DIR / "src" / "05_interactive_dashboard.py"),
        ("7/7 Generating Power BI Project (.pbip + TMDL + PBIR)", BASE_DIR / "src" / "06_powerbi_pbip_generator.py"),
    ]

    for label, script_path in steps:
        print(f"\n>>> [{label}] ...")
        mod = load_module(script_path.stem, script_path)
        if hasattr(mod, "run"):
            mod.run()
        elif hasattr(mod, "main"):
            mod.main()

    print("\n" + "=" * 65)
    print("  PIPELINE COMPLETED SUCCESSFULLY!")
    print("=" * 65)


if __name__ == "__main__":
    main()

import csv
from pathlib import Path

import duckdb

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
SQL_DIR = PROJECT_DIR / "sql"
DATABASE_PATH = PROJECT_DIR / "data" / "processed" / "harvestiq.duckdb"
QUALITY_REPORT_DIR = PROJECT_DIR / "data" / "quality_reports"
RECONCILIATION_PATH = QUALITY_REPORT_DIR / "row_reconciliation.csv"


def main():
    csv_files = sorted(RAW_DIR.glob("SCGP_kapas_*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No SCGP_kapas_*.csv files found in {RAW_DIR}")

    sql_files = sorted(SQL_DIR.glob("[0-9][0-9]_*.sql"))
    if not sql_files:
        raise FileNotFoundError(f"No numbered SQL build files found in {SQL_DIR}")

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(DATABASE_PATH))
    try:
        csv_paths = [str(path.resolve()) for path in csv_files]
        con.execute(
            """CREATE OR REPLACE TABLE raw_transactions AS
               SELECT * FROM read_csv(
                   ?, header = true, all_varchar = true,
                   union_by_name = true, filename = true
               )""",
            [csv_paths],
        )
        raw_rows = con.execute(
            "SELECT COUNT(*) FROM raw_transactions"
        ).fetchone()[0]

        print(f"Loaded raw_transactions: {raw_rows} rows from {len(csv_files)} files")
        for sql_file in sql_files:
            con.execute(sql_file.read_text(encoding="utf-8"))
            print(f"Executed {sql_file.relative_to(PROJECT_DIR)}")

        for table_name in ("clean_transactions", "transaction_measures"):
            row_count = con.execute(
                f'SELECT COUNT(*) FROM "{table_name}"'
            ).fetchone()[0]
            if row_count != raw_rows:
                raise RuntimeError(
                    f"{table_name} has {row_count} rows; expected {raw_rows}"
                )
            print(f"Built {table_name}: {row_count} rows")

        reconciliation = []
        for csv_file in csv_files:
            source_rows = con.execute(
                "SELECT COUNT(*) FROM read_csv(?, header=true, all_varchar=true, union_by_name=true)",
                [str(csv_file.resolve())],
            ).fetchone()[0]
            loaded_rows = con.execute(
                "SELECT COUNT(*) FROM clean_transactions WHERE source_file = ?",
                [csv_file.name],
            ).fetchone()[0]
            difference = loaded_rows - source_rows
            reconciliation.append({
                "source_file": csv_file.name,
                "source_rows": source_rows,
                "loaded_rows": loaded_rows,
                "difference": difference,
            })
            print(
                f"Reconciled {csv_file.name}: source={source_rows}, "
                f"loaded={loaded_rows}, difference={difference}"
            )

        failed_files = [row for row in reconciliation if row["difference"] != 0]
        if failed_files:
            raise RuntimeError(f"Source-to-clean row reconciliation failed: {failed_files}")

        QUALITY_REPORT_DIR.mkdir(parents=True, exist_ok=True)
        with RECONCILIATION_PATH.open("w", newline="", encoding="utf-8") as report_file:
            writer = csv.DictWriter(
                report_file,
                fieldnames=["source_file", "source_rows", "loaded_rows", "difference"],
            )
            writer.writeheader()
            writer.writerows(reconciliation)

        high_moisture_rows = con.execute(
            "SELECT COUNT(*) FROM clean_transactions WHERE high_moisture_flag"
        ).fetchone()[0]
        print(f"Reconciliation passed: {len(reconciliation)} files, 0 row differences")
        print(f'Rows with "High" moisture mapped to 12% and flagged: {high_moisture_rows}')
        print(f"Reconciliation report: {RECONCILIATION_PATH}")
        print(f"DuckDB build complete: {DATABASE_PATH}")
    finally:
        con.close()


if __name__ == "__main__":
    main()

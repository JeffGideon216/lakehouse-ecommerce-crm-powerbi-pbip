"""Valida a integridade básica do modelo semântico Power BI em formato TMDL."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SEMANTIC_MODEL_DIR = ROOT_DIR / "Dashboard Ecomerce.SemanticModel" / "definition"


def extract_table_columns(tmdl_path: Path) -> set[str]:
    """Extrai os nomes de colunas declaradas em um arquivo .tmdl de tabela."""
    columns: set[str] = set()
    for line in tmdl_path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^\tcolumn\s+([^\s]+)", line)
        if match:
            columns.add(match.group(1).strip("'\""))
    return columns


def validate_model() -> list[str]:
    """Executa verificações estruturais no modelo TMDL e retorna erros encontrados."""
    errors: list[str] = []
    model_file = SEMANTIC_MODEL_DIR / "model.tmdl"
    relationships_file = SEMANTIC_MODEL_DIR / "relationships.tmdl"
    tables_dir = SEMANTIC_MODEL_DIR / "tables"

    if not model_file.exists():
        return [f"Arquivo não encontrado: {model_file}"]

    model_text = model_file.read_text(encoding="utf-8")
    if "__PBI_TimeIntelligenceEnabled = 0" not in model_text:
        errors.append("Auto Date/Time não está desativado (__PBI_TimeIntelligenceEnabled = 0).")

    ref_tables = re.findall(r"^ref table\s+(.+)$", model_text, flags=re.MULTILINE)
    table_columns: dict[str, set[str]] = {}

    for table_name in ref_tables:
        table_name = table_name.strip()
        if table_name.startswith(("LocalDateTable_", "DateTableTemplate_")):
            errors.append(f"Tabela automática de data encontrada: {table_name}")
            continue

        table_file = tables_dir / f"{table_name}.tmdl"
        if not table_file.exists():
            errors.append(f"Arquivo de tabela ausente para '{table_name}': {table_file}")
            continue
        table_columns[table_name] = extract_table_columns(table_file)

    cal_file = tables_dir / "dim_calendario.tmdl"
    if cal_file.exists() and "dataCategory: Time" not in cal_file.read_text(encoding="utf-8"):
        errors.append("Tabela dim_calendario não está marcada com 'dataCategory: Time'.")

    if relationships_file.exists():
        rel_text = relationships_file.read_text(encoding="utf-8")
        endpoints = re.findall(r"^\t(?:fromColumn|toColumn):\s+([^\.\s]+)\.([^\s]+)", rel_text, flags=re.MULTILINE)
        for tbl, col in endpoints:
            if tbl not in table_columns:
                errors.append(f"Relacionamento referencia tabela inexistente: {tbl}.{col}")
            elif col not in table_columns[tbl]:
                errors.append(f"Relacionamento referencia coluna inexistente: {tbl}.{col}")

    return errors


def main() -> int:
    errors = validate_model()
    if errors:
        print("Falhas encontradas na validação TMDL:")
        for err in errors:
            print(f" - {err}")
        return 1

    tables_dir = SEMANTIC_MODEL_DIR / "tables"
    tables = sorted(p.stem for p in tables_dir.glob("*.tmdl"))
    print(f"Modelo TMDL válido! {len(tables)} tabelas encontradas: {', '.join(tables)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

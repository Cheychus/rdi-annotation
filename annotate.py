import sssom
import os
from arctrl import ARC, ArcTable, CompositeColumn, CompositeCell, OntologyAnnotation

MAPPING_PATH = os.environ["MAPPING"]
ARC_PATH = "."


def load_mapping(path: str):
    print(f"Loading SSSOM mapping: {path}")
    mapping = sssom.parse_tsv(path)
    print(f"Loaded {len(mapping.df)} mapping entries")
    return mapping


def load_arc(path: str):
    arc = ARC.load(path)
    # Workaround for arctrl LICENSE issue
    if arc.License is not None:
        arc.License.StaticHash = hash(arc.License)
    return arc


def collect_terms(arc: ARC) -> list[OntologyAnnotation]:
    tables: list[ArcTable] = []
    for entity in [*arc.Studies, *arc.Assays]:
        tables.extend(entity.Tables)

    columns: list[CompositeColumn] = []
    for table in tables:
        columns.extend(table.Columns)

    cells: list[CompositeCell] = []
    for column in columns:
        cells.extend(column.cells)

    terms: list[OntologyAnnotation] = []
    for column in columns:
        term = column.header.TryGetTerm()
        if term is not None:
            terms.append(term)

    for cell in cells:
        if cell.is_term:
            terms.append(cell.AsTerm)
        elif cell.is_unitized:
            terms.append(cell.AsUnitized[1])

    filtered_terms = [term for term in terms if term.Name]
    return filtered_terms


def annotate_terms(
    terms: list[OntologyAnnotation],
    mapping: sssom.MappingSetDataFrame,
) -> str:
    df = mapping.df
    matched = 0
    changes: list[str] = []

    for term in terms:
        matches = df[df["subject_label"] == term.Name]

        if matches.empty:
            continue

        matched += 1
        target_id: str = matches.iloc[0]["object_id"]
        source = target_id.split(":", 1)[0]

        if term.TermSourceREF == source and term.TermAccessionNumber == target_id:
            continue

        changes.append(
            f"{term.Name}: "
            f"({term.TermSourceREF}, {term.TermAccessionNumber}) "
            f"-> ({source}, {target_id})"
        )

        term.TermSourceREF = source
        term.TermAccessionNumber = target_id

    summary = (
        f"Inspected: {len(terms)} | "
        f"Matched: {matched} | "
        f"Changed: {len(changes)} | "
        f"Already correct: {matched - len(changes)} | "
        f"Unmatched: {len(terms) - matched}"
    )

    return "\n".join([summary, *changes])


arc = load_arc(ARC_PATH)
mapping = load_mapping(MAPPING_PATH)
terms = collect_terms(arc)
report = annotate_terms(terms, mapping)

arc.Update(ARC_PATH)
print(report)

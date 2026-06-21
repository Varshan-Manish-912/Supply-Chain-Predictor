import os
import json

from trade.qwen_enrichment import (
    extract_json_from_context,
    merge_jsons_python,
    normalize_json
)


def run_enrichment_pipeline(
    context_path,
    data_dir
):

    raw_extractions_path = os.path.join(
        data_dir,
        "raw_extractions.json"
    )

    merged_path = os.path.join(
        data_dir,
        "merged_enrichment.json"
    )

    normalized_path = os.path.join(
        data_dir,
        "normalized_enrichment.json"
    )

    with open(
        context_path,
        "r",
        encoding="utf-8"
    ) as f:

        context = f.read()

    print(
        f"Context Size: {len(context)}"
    )

    chunks = [
        chunk.strip()
        for chunk in context.split(
            "=" * 80
        )
        if chunk.strip()
    ]

    print(
        f"Found {len(chunks)} chunks"
    )

    all_jsons = []

    for i, chunk in enumerate(
        chunks,
        start=1
    ):

        print("\n")
        print("=" * 80)
        print(
            f"PROCESSING CHUNK {i}"
        )
        print("=" * 80)

        try:

            result = extract_json_from_context(
                chunk
            )

            all_jsons.append(
                result
            )

            print(
                json.dumps(
                    result,
                    indent=4
                )
            )

        except Exception as e:

            print(
                f"FAILED CHUNK {i}"
            )

            print(e)

    print("\n")
    print("=" * 80)
    print("SAVING RAW EXTRACTIONS")
    print("=" * 80)

    with open(
        raw_extractions_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            all_jsons,
            f,
            indent=4
        )

    print(
        f"Saved {raw_extractions_path}"
    )

    print("\n")
    print("=" * 80)
    print("MERGING JSONS")
    print("=" * 80)

    merged_json = merge_jsons_python(
        all_jsons
    )

    print(
        json.dumps(
            merged_json,
            indent=4
        )
    )

    with open(
        merged_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            merged_json,
            f,
            indent=4
        )

    print(
        f"\nSaved {merged_path}"
    )

    print("\n")
    print("=" * 80)
    print("NORMALIZING JSON")
    print("=" * 80)

    normalized_json = normalize_json(
        merged_json
    )

    print(
        json.dumps(
            normalized_json,
            indent=4
        )
    )

    with open(
        normalized_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            normalized_json,
            f,
            indent=4
        )

    print(
        f"\nSaved {normalized_path}"
    )

    print("\n")
    print("=" * 80)
    print("PIPELINE COMPLETE")
    print("=" * 80)

    return normalized_json

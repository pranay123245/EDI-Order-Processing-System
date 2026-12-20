# EDI Order Processing System

An educational demo that reads a synthetic EDI X12 850 Purchase Order, validates basic fields, and generates JSON and XML outputs.

> **Scope:** This is a Python-based learning simulator. It does not connect to or execute inside IBM Sterling B2B Integrator or Sterling Map Editor. Use only synthetic data; never commit employer/client files, credentials, partner identifiers, or proprietary maps.

## Features
- Reads a sample X12 850 file using `~` as segment terminator and `*` as element separator.
- Extracts purchase order number/date, buyer/seller IDs, and PO1 line items.
- Validates the order number, line items, quantity, and unit price.
- Generates JSON and XML outputs in `output/`.

## Requirements
- Python 3.10 or newer
- No third-party dependencies

## Run
From the repository root:

```bash
python main.py
```

Expected result: a success message and generated files:
- `output/purchase_order.json`
- `output/purchase_order.xml`

## Sample workflow
1. Read `sample_data/sample_850.edi`.
2. Parse selected EDI segments (`BEG`, `N1`, `PO1`).
3. Validate required order data.
4. Write normalized JSON and XML output.

## Example use cases
- Practice EDI segment parsing.
- Demonstrate basic validation and format transformation.
- Explain the difference between EDI input and XML output.

## Limitations
This parser intentionally supports only a small educational subset of X12 850 and is not a production EDI parser. Production integrations require complete X12 implementation guides, delimiter/ISA handling, control-number validation, acknowledgments, error handling, and partner-specific rules. IBM Sterling integration would require a properly licensed/configured Sterling environment and separately implemented maps/business processes.

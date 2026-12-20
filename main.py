"""Demo EDI X12 850 purchase order parser.

This is a learning simulator. It does not connect to IBM Sterling B2B Integrator.
Uses synthetic sample data only.
"""
from pathlib import Path
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
INPUT_FILE = ROOT / "sample_data" / "sample_850.edi"
OUTPUT_DIR = ROOT / "output"


def parse_edi_850(text: str) -> dict:
    """Parse a small educational subset of an X12 850 transaction."""
    result = {"purchase_order": None, "order_date": None, "buyer_id": None,
              "seller_id": None, "items": []}

    segments = [s.strip() for s in text.replace("\n", "").split("~") if s.strip()]
    for segment in segments:
        fields = segment.split("*")
        tag = fields[0]

        if tag == "BEG":
            if len(fields) > 3:
                result["purchase_order"] = fields[3]
            if len(fields) > 5:
                result["order_date"] = fields[5]
        elif tag == "N1" and len(fields) > 3:
            if fields[1] == "BY":
                result["buyer_id"] = fields[4] if len(fields) > 4 else fields[2]
            elif fields[1] == "SE":
                result["seller_id"] = fields[4] if len(fields) > 4 else fields[2]
        elif tag == "PO1":
            if len(fields) < 5:
                raise ValueError(f"PO1 segment has too few fields: {segment}")
            result["items"].append({
                "line_number": fields[1],
                "quantity": fields[2],
                "unit_of_measure": fields[3],
                "unit_price": fields[4],
                "product_id_qualifier": fields[6] if len(fields) > 6 else "",
                "product_id": fields[7] if len(fields) > 7 else ""
            })

    validate_order(result)
    return result


def validate_order(order: dict) -> None:
    errors = []
    if not order["purchase_order"]:
        errors.append("Missing purchase order number (BEG segment).")
    if not order["items"]:
        errors.append("No line items found (PO1 segments).")
    for item in order["items"]:
        try:
            if float(item["quantity"]) <= 0:
                errors.append(f"Quantity must be positive on line {item['line_number']}.")
            if float(item["unit_price"]) < 0:
                errors.append(f"Unit price cannot be negative on line {item['line_number']}.")
        except ValueError:
            errors.append(f"Invalid quantity or price on line {item['line_number']}.")
    if errors:
        raise ValueError("Order validation failed:\n- " + "\n- ".join(errors))


def order_to_xml(order: dict) -> str:
    root = ET.Element("PurchaseOrder")
    for key in ("purchase_order", "order_date", "buyer_id", "seller_id"):
        child = ET.SubElement(root, key)
        child.text = order.get(key) or ""
    items_node = ET.SubElement(root, "Items")
    for item in order["items"]:
        item_node = ET.SubElement(items_node, "Item")
        for key, value in item.items():
            child = ET.SubElement(item_node, key)
            child.text = str(value)
    return ET.tostring(root, encoding="unicode", xml_declaration=False)


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    source = INPUT_FILE.read_text(encoding="utf-8")
    order = parse_edi_850(source)

    json_path = OUTPUT_DIR / "purchase_order.json"
    xml_path = OUTPUT_DIR / "purchase_order.xml"
    json_path.write_text(json.dumps(order, indent=2), encoding="utf-8")
    xml_path.write_text(order_to_xml(order), encoding="utf-8")

    print("EDI 850 processed successfully.")
    print(f"Purchase order: {order['purchase_order']}")
    print(f"Line items: {len(order['items'])}")
    print(f"JSON output: {json_path.relative_to(ROOT)}")
    print(f"XML output: {xml_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

import argparse
import hashlib
import json
import math
import unicodedata
from datetime import datetime, timezone
from pathlib import Path


def canonicalize_value(val):
    """Chuẩn hóa đệ quy key, số và chuỗi để khớp 100% với hhmCanonicalize() trong JS."""
    if isinstance(val, bool) or val is None:
        return val
    if isinstance(val, int):
        return val
    if isinstance(val, float):
        if not math.isfinite(val):
            return None
        # Làm tròn 6 chữ số thập phân để tránh nhiễu dấu phẩy động
        rounded = round(val, 6)
        return int(rounded) if rounded.is_integer() else rounded
    if isinstance(val, str):
        return unicodedata.normalize("NFC", val)
    if isinstance(val, list):
        return [canonicalize_value(item) for item in val]
    if isinstance(val, dict):
        return {
            unicodedata.normalize("NFC", str(k)): canonicalize_value(v)
            for k, v in sorted(val.items(), key=lambda kv: str(kv[0]))
        }
    return str(val)


def canonical_stations_json(stations: dict) -> str:
    normalized = canonicalize_value(stations)
    return json.dumps(normalized, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def compute_stations_sha256(stations: dict) -> str:
    canonical = canonical_stations_json(stations).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def sign_file(input_path: Path, output_path: Path, update_timestamp: bool = True) -> str:
    payload = json.loads(input_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("stations"), dict):
        raise ValueError("File JSON phải có object gốc và trường 'stations' dạng dict.")

    digest = compute_stations_sha256(payload["stations"])
    payload["sha256"] = digest
    if update_timestamp:
        payload["generated_at"] = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

    output_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return digest


def main() -> None:
    parser = argparse.ArgumentParser(description="Ký SHA-256 chuẩn hóa cho payload.stations")
    parser.add_argument("input_file", nargs="?", default="latest_Led.json")
    parser.add_argument("-o", "--output", default=None)
    parser.add_argument("--keep-timestamp", action="store_true")
    args = parser.parse_args()

    in_path = Path(args.input_file)
    out_path = Path(args.output) if args.output else in_path
    digest = sign_file(in_path, out_path, update_timestamp=not args.keep_timestamp)
    print(f"OK | sha256={digest} | output={out_path}")


if __name__ == "__main__":
    main()
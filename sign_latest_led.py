import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def canonical_stations_json(stations: dict) -> str:
    """
    Khớp với JSON.stringify(hhmCanonicalize(stationsObj)) trong JS:
    - Sắp xếp khóa đệ quy (sort_keys=True)
    - Không khoảng trắng thừa (separators=(",", ":"))
    - Giữ ký tự Unicode UTF-8 (ensure_ascii=False)
    """
    return json.dumps(stations, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def compute_stations_sha256(stations: dict) -> str:
    canonical = canonical_stations_json(stations).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def sign_file(input_path: Path, output_path: Path, update_timestamp: bool = True) -> str:
    raw_text = input_path.read_text(encoding="utf-8")
    payload = json.loads(raw_text)

    if not isinstance(payload, dict) or not isinstance(payload.get("stations"), dict):
        raise ValueError("File JSON phải là object và có trường 'stations' dạng dict.")

    stations = payload["stations"]
    digest = compute_stations_sha256(stations)

    payload["sha256"] = digest
    if update_timestamp:
        payload["generated_at"] = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

    output_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return digest


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Tính SHA-256 cho payload.stations (sort_keys=True) và ghi vào latest_Led.json"
    )
    parser.add_argument(
        "input_file",
        nargs="?",
        default="latest_Led.json",
        help="Đường dẫn file JSON đầu vào (mặc định: latest_Led.json)",
    )
    parser.add_argument(
        "-o",
        "--output",
        default=None,
        help="Đường dẫn file JSON đầu ra (mặc định: ghi đè input_file)",
    )
    parser.add_argument(
        "--keep-timestamp",
        action="store_true",
        help="Giữ nguyên generated_at hiện có thay vì cập nhật thời điểm hiện tại",
    )
    args = parser.parse_args()

    in_path = Path(args.input_file)
    out_path = Path(args.output) if args.output else in_path

    digest = sign_file(in_path, out_path, update_timestamp=not args.keep_timestamp)
    print(f"OK | sha256={digest} | output={out_path}")


if __name__ == "__main__":
    main()

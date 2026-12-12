#!/usr/bin/env python3
"""qrcheck: Zero-dependency CLI to build and validate Wi-Fi QR payload strings."""
import argparse, sys

def build_wifi_payload(ssid: str, password: str = "", enc: str = "WPA") -> str:
    esc = lambda s: s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace(":", "\\:")
    if enc == "nopass":
        return f"WIFI:T:nopass;S:{esc(ssid)};;"
    return f"WIFI:T:{enc};S:{esc(ssid)};P:{esc(password)};;"

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Generate escaped Wi-Fi QR payload string.")
    p.add_argument("ssid", help="Wi-Fi SSID")
    p.add_argument("--password", default="", help="Wi-Fi password")
    p.add_argument("--enc", default="WPA", choices=["WPA", "WEP", "nopass"])
    args = p.parse_args(argv)
    print(build_wifi_payload(args.ssid, args.password, args.enc))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""
qrgen.py

Program interaktif berbasis teks untuk membuat QR Code dari berbagai
jenis data: URL, WiFi, Teks bebas, Kontak (vCard), Email, SMS,
Telepon, dan Lokasi (Geo).

Instal dependency dulu (sekali saja):
    pip install qrcode[pil]

Cara pakai:
    python qrgen.py
    (lalu ikuti menu yang muncul)
"""

import sys
import re
import qrcode


# ---------- util ----------

def ask(prompt: str, allow_empty: bool = False) -> str:
    while True:
        val = input(prompt).strip()
        if val or allow_empty:
            return val
        print("  -> tidak boleh kosong, coba lagi.")


def escape_wifi(value: str) -> str:
    # Karakter spesial di format WIFI: harus di-escape dengan backslash
    return re.sub(r'([\\;,":])', r'\\\1', value)


def save_qrcode_image(data: str, output_name: str) -> str:
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    try:
        # Cara normal, pakai Pillow (butuh komponen C, tidak selalu jalan di iOS)
        img = qr.make_image(fill_color="black", back_color="white")
    except ImportError:
        # Fallback: writer PNG murni Python, tidak butuh Pillow.
        # Dipakai otomatis di platform seperti iOS (a-Shell) yang menolak
        # binary C Pillow karena aturan code signing.
        from qrcode.image.pure import PyPNGImage
        img = qr.make_image(image_factory=PyPNGImage)

    output_path = f"{output_name}.png"
    img.save(output_path)
    return output_path


# ---------- builder tiap jenis QR ----------

def build_url() -> str:
    url = ask("Masukkan URL (contoh: https://contoh.com): ")
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url


def build_wifi() -> str:
    ssid = ask("Nama WiFi (SSID): ")
    security = ask("Tipe keamanan [WPA/WEP/nopass] (default WPA): ", allow_empty=True) or "WPA"
    security = security.upper()
    password = ""
    if security != "NOPASS":
        password = ask("Password WiFi: ")
    hidden = ask("SSID disembunyikan? [y/n] (default n): ", allow_empty=True).lower() == "y"

    parts = [f"T:{security}", f"S:{escape_wifi(ssid)}"]
    if security != "NOPASS":
        parts.append(f"P:{escape_wifi(password)}")
    if hidden:
        parts.append("H:true")
    return "WIFI:" + ";".join(parts) + ";;"


def build_text() -> str:
    return ask("Masukkan teks bebas: ")


def build_contact() -> str:
    name = ask("Nama lengkap: ")
    phone = ask("Nomor telepon (boleh kosong): ", allow_empty=True)
    email = ask("Email (boleh kosong): ", allow_empty=True)
    org = ask("Perusahaan/organisasi (boleh kosong): ", allow_empty=True)

    lines = ["BEGIN:VCARD", "VERSION:3.0", f"N:{name}", f"FN:{name}"]
    if org:
        lines.append(f"ORG:{org}")
    if phone:
        lines.append(f"TEL:{phone}")
    if email:
        lines.append(f"EMAIL:{email}")
    lines.append("END:VCARD")
    return "\n".join(lines)


def build_email() -> str:
    to = ask("Alamat email tujuan: ")
    subject = ask("Subjek (boleh kosong): ", allow_empty=True)
    body = ask("Isi pesan (boleh kosong): ", allow_empty=True)
    data = f"mailto:{to}"
    query = []
    if subject:
        query.append(f"subject={subject}")
    if body:
        query.append(f"body={body}")
    if query:
        data += "?" + "&".join(query)
    return data


def build_sms() -> str:
    number = ask("Nomor tujuan (contoh: 081234567890): ")
    message = ask("Isi pesan (boleh kosong): ", allow_empty=True)
    return f"smsto:{number}:{message}" if message else f"smsto:{number}"


def build_phone() -> str:
    number = ask("Nomor telepon (contoh: +6281234567890): ")
    return f"tel:{number}"


def build_geo() -> str:
    lat = ask("Latitude (contoh: -7.257): ")
    lon = ask("Longitude (contoh: 112.752): ")
    return f"geo:{lat},{lon}"


MENU = {
    "1": ("URL / Website", build_url),
    "2": ("WiFi", build_wifi),
    "3": ("Teks bebas", build_text),
    "4": ("Kontak (vCard)", build_contact),
    "5": ("Email", build_email),
    "6": ("SMS", build_sms),
    "7": ("Telepon", build_phone),
    "8": ("Lokasi (Geo)", build_geo),
}


def main():
    print("=" * 45)
    print(" QR CODE GENERATOR ")
    print("=" * 45)
    print("Pilih jenis QR Code yang ingin dibuat:\n")
    for key, (label, _) in MENU.items():
        print(f"  {key}. {label}")
    print()

    choice = ask("Masukkan pilihan (1-8): ")
    if choice not in MENU:
        print("Pilihan tidak valid.")
        sys.exit(1)

    label, builder = MENU[choice]
    print(f"\n--- Membuat QR Code: {label} ---")
    data = builder()

    output_name = ask("\nNama file output (tanpa .png, kosongkan untuk 'qrcode'): ", allow_empty=True) or "qrcode"
    path = save_qrcode_image(data, output_name)

    print(f"\nData yang di-encode:\n{data}")
    print(f"\nQR Code berhasil disimpan ke: {path}")


if __name__ == "__main__":
    main()

# QR Code Generator (qrgen)

Program Python interaktif berbasis teks untuk membuat QR Code dari berbagai jenis data: URL, WiFi, teks bebas, kontak (vCard), email, SMS, telepon, dan lokasi (geo).

## Fitur

- Menu interaktif di terminal — tinggal pilih jenis QR yang mau dibuat
- 8 jenis data yang didukung:
  1. URL / Website
  2. WiFi (SSID + password, auto-escape karakter spesial)
  3. Teks bebas
  4. Kontak (vCard)
  5. Email
  6. SMS
  7. Telepon
  8. Lokasi (Geo / koordinat)
- Output berupa file `.png` yang bisa langsung dipindai kamera HP

## Instalasi

```bash
git clone https://github.com/Riyan2502/QR-Code-generator.git
cd QR-Code-generator
pip install -r requirements.txt
```

## Cara Pakai

```bash
python qrgen.py
```

Ikuti menu yang muncul di terminal, isi data yang diminta, lalu QR Code akan otomatis tersimpan sebagai file `.png`.

### Contoh: membuat QR WiFi

```
Masukkan pilihan (1-8): 2
Nama WiFi (SSID): RumahRiyan
Tipe keamanan [WPA/WEP/nopass] (default WPA): WPA
Password WiFi: passwordku123
SSID disembunyikan? [y/n] (default n): n
Nama file output (tanpa .png, kosongkan untuk 'qrcode'): wifi_rumah
```

Hasil: `wifi_rumah.png` — begitu dipindai kamera HP, langsung muncul opsi "Connect to WiFi".

## Requirements

- Python 3.8+
- [`qrcode[pil]`](https://pypi.org/project/qrcode/) (lihat `requirements.txt`)

## Lisensi

Proyek ini dilisensikan di bawah [MIT License](LICENSE).

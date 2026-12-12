# SylDamga v2 — Dijital Mühür & Steganografi

> QR code generation, LSB steganography, Orkhon transliteration, face recognition

[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://python.org)
[![SYL](https://img.shields.io/badge/language-SYL-cyan.svg)](https://github.com/mustafa-soylu-full-stack-developer/syl)
[![Live](https://img.shields.io/badge/live-GitHub%20Pages-green.svg)](https://mustafa-soylu-full-stack-developer.github.io/syldamga/)

**[Canli Site / Live Site](https://mustafa-soylu-full-stack-developer.github.io/syldamga/)** — [GitHub](https://github.com/mustafa-soylu-full-stack-developer/syldamga) — [Issues](https://github.com/mustafa-soylu-full-stack-developer/syldamga/issues)

---

## Turkce

SylDamga v2, gorsel icine gizli mesaj, link ve telefon numarasi gonderen gelismis steganografi motorudur. LSB yontemiyle AES-256-GCM sifreli veri gomme, yuz tanima ile kilitleme, Orhun (Eski Turkce MS 7. yuzyil) transliterasyon, dHash gorsel parmak izi.

### Ozellikler

- LSB steganografi: piksel basi 1-2 bit gizleme
- AES-256-GCM sifreleme + cift katmanli koruma
- Yuz tanima ile kilitli erisim
- Orhun (Eski Turkce) Unicode transliterasyon
- dHash: gorsel parmak izi ve kopyalama tespiti
- URL guvenlik denetimi: zarali protokol engeli
- register_codec() ile ozel gomme algoritmasi

### Kurulum

```bash
git clone https://github.com/mustafa-soylu-full-stack-developer/syldamga.git
cd syldamga
pip install Pillow cryptography qrcode[pil]

# Kullanim:
from syl.syldamga_v2 import SylDamgaV2, DamgaPaketi
motor = SylDamgaV2()
paket = DamgaPaketi(mesaj="Gizli!", link="https://example.com")
motor.gom("foto.png", paket, sifre="Sifre123!", cikti="damgali.png")
paket2 = motor.cikart("damgali.png", sifre="Sifre123!")
print(paket2.mesaj)
```

---

## English

SylDamga v2 embeds secret messages, links and phone numbers inside images. LSB method with AES-256-GCM encrypted data embedding, face recognition locking, Orkhon (Old Turkic 7th century) transliteration, dHash image fingerprint.

### Features

- LSB steganography: 1-2 bits per pixel hidden
- AES-256-GCM encryption + double-layer protection
- Face recognition locked access
- Orkhon (Old Turkic) Unicode transliteration
- dHash: image fingerprint and copy detection
- URL security audit: malicious protocol blocking
- Extensible via register_codec()

---

## SYL Ekosistemi

Bu proje SYL programlama dili ekosistemi ile geliştirilmiştir.

| Modül | Aciklama |
|-------|----------|
| [SYL](https://github.com/mustafa-soylu-full-stack-developer/syl) | Iki dilli programlama dili (TR/EN) |
| [SylSir v2](https://github.com/mustafa-soylu-full-stack-developer/sylsir) | RSA-4096 + AES-256-GCM sifreleme |
| [SylDamga v2](https://github.com/mustafa-soylu-full-stack-developer/syldamga) | QR kod, steganografi, Orhun |
| [SylAmbar](https://github.com/mustafa-soylu-full-stack-developer/sylambar) | JSON belge veritabani |
| [SylOz](https://github.com/mustafa-soylu-full-stack-developer/syloz) | SHA-256/512/BLAKE2b ozet motoru |
| [SylGor](https://github.com/mustafa-soylu-full-stack-developer/sylgor) | .syl → HTML5 donusturucu |

---

## PWA — Cihazina Yukle / Install on Device

| Platform | Steps |
|----------|-------|
| Android | Chrome → menu → Add to Home Screen |
| iPhone/iPad | Safari → Share → Add to Home Screen |
| Windows/Mac | Chrome/Edge → address bar icon → Install |

Internetsiz calisir · Reklam yok · Veri toplanmaz · MIT lisansi

---

## Katki / Contributing

- [Oneri Gonder / Suggest an improvement](https://github.com/mustafa-soylu-full-stack-developer/syldamga/issues/new?template=suggestion.md)
- [Hata Bildir / Report a bug](https://github.com/mustafa-soylu-full-stack-developer/syldamga/issues/new?template=bug_report.md)
- Pull Request: `main` branch'ine gonderin, CI gecmeli

---

## Iletisim / Contact

[![GitHub](https://img.shields.io/badge/GitHub-mustafa-soylu-full-stack-developer-black.svg?logo=github)](https://github.com/mustafa-soylu-full-stack-developer)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mustafa%20SOYLU-0077B5.svg?logo=linkedin)](https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/)
[![X](https://img.shields.io/badge/X-mustafasoylu-black.svg?logo=x)](https://x.com/mustafasoylu)

---

<sub>Mustafa SOYLU tarafindan insanlik adina ucretsiz gelistirilmistir. / Developed free of charge by Mustafa SOYLU for the benefit of everyone.</sub>

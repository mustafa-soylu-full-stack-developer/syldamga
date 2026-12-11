# 🔳 SylDamga v2 — Görsel İçine Gizle, Yüzle Aç

[![License](https://img.shields.io/badge/license-MIT-green)](#{})
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](#{})
[![PWA](https://img.shields.io/badge/PWA-ready-purple)](#{})

> **[🌐 Canlı Site](https://mustafa-soylu-full-stack-developer.github.io/syldamga/)** · [GitHub](https://github.com/mustafa-soylu-full-stack-developer/syldamga)

## Bu Ne İşe Yarar?

Normal bir aile fotoğrafının, ürün görselinin ya da vesikalığın içine
**gizli mesaj, link veya telefon numarası** gömin. Görsel dışarıdan
sıradan görünür — içindeki sırı yalnızca şifreyi bilen açabilir.
İsteğe bağlı olarak **yüz tanıma** ile kilitleyebilirsiniz.

## Özellikler

- **LSB Steganografi**: piksel başına 1-2 bit gizleme, görsel fark yok
- **AES-256-GCM Şifreleme**: gizlenmeden önce veri şifrelenir
- **Çift Katmanlı Koruma**: iki ayrı şifre, iki katman AES
- **Yüz Tanıma**: Face API.js ile gerçek zamanlı doğrulama
- **Profil Sistemi**: her görsel için ayrı ayar
- **dHash Parmak İzi**: telif hakkı / orijinallik tespiti
- **Genişletilebilir**: `register_codec()` ile özel algoritma

## Kurulum

```bash
pip install Pillow cryptography
from syl.syldamga_v2 import SylDamgaV2, DamgaPaketi

motor = SylDamgaV2()
paket = DamgaPaketi(mesaj="Gizli!", link="https://example.com")
motor.gom("foto.png", paket, sifre="Gizli123!", cikti="damgali.png")
paket2 = motor.cikart("damgali.png", sifre="Gizli123!")
print(paket2.mesaj)
```

---
[![GitHub](https://img.shields.io/badge/GitHub-mustafa-soylu-full-stack-developer-black?logo=github)](https://github.com/mustafa-soylu-full-stack-developer)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mustafa%20SOYLU-0077B5?logo=linkedin)](https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/)

<sub>Mustafa SOYLU tarafından insanlık adına ücretsiz. MIT lisansı.</sub>

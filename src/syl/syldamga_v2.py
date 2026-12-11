# -*- coding: utf-8 -*-
"""
syldamga_v2.py  —  Gelismis Steganografi & Dijital Damga Motoru

Ozellikler:
  - LSB (Least Significant Bit) steganografi: PNG gorsellerine veri gomme
  - Cift katmanli koruma: AES-256-GCM sifreleme + sifre kilidi
  - Yuklenebilir veri: mesaj + link + telefon + yonlendirme URL
  - Profil/ayar sistemi: her gorsel icin ayri sifre/link/mesaj
  - dHash: gorsel parmak izi (kopyalama tespiti)
  - Genisletme: register_codec() ile ozel gomme algoritmasi

Versiyon   : 2.65
Gelistirici: Mustafa SOYLU
LinkedIn   : https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/
X (Twitter): https://x.com/mustafasoylu
"""
from __future__ import annotations
import hashlib, hmac, io, json, os, struct
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

try:
    from PIL import Image
    _PIL = True
except ImportError:
    _PIL = False

try:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives import hashes as _hashes
    _CRYPTO = True
except ImportError:
    _CRYPTO = False


class SylDamgaV2Error(Exception):
    """SylDamga v2 hatalari icin."""


# ----------------------------------------------------------------
# Veri yapisi: gizlenecek paket
# ----------------------------------------------------------------
@dataclass
class DamgaPaketi:
    """Gorsel icine gomulecek tum veriyi tutar."""
    mesaj:     str = ""
    link:      str = ""
    telefon:   str = ""
    yonlendir: str = ""
    ozel:      dict = field(default_factory=dict)
    surum:     int = 2

    def dogrula(self):
        if len(self.mesaj.encode()) > 4096:
            raise SylDamgaV2Error("Mesaj max 4096 byte")
        if self.link and not self.link.startswith(("http://","https://")):
            raise SylDamgaV2Error("link http(s):// ile basmali")
        return self

    def to_bytes(self) -> bytes:
        self.dogrula()
        return json.dumps({
            "v": self.surum,
            "m": self.mesaj,
            "l": self.link,
            "t": self.telefon,
            "r": self.yonlendir,
            "x": self.ozel,
        }, ensure_ascii=False, separators=(",",":")).encode("utf-8")

    @classmethod
    def from_bytes(cls, data: bytes) -> "DamgaPaketi":
        d = json.loads(data.decode("utf-8"))
        return cls(
            mesaj=d.get("m",""), link=d.get("l",""),
            telefon=d.get("t",""), yonlendir=d.get("r",""),
            ozel=d.get("x",{}), surum=d.get("v",2)
        )


# ----------------------------------------------------------------
# Profil/Ayar sistemi
# ----------------------------------------------------------------
@dataclass
class DamgaProfili:
    """
    Bir gorsel icin tam ayar seti.
    Birden fazla gorsel icin farkli profiller kullanilabilir.
    """
    gorsel_yolu:   str = ""
    sifre:         str = ""           # AES turetme parolasi
    ikinci_sifre:  str = ""           # cift katmanli koruma
    yuz_tanima:    bool = False        # yuz tanima zorunlu mu
    izin_verilen:  list = field(default_factory=list)  # izinli yuz ID'leri
    paket:         DamgaPaketi = field(default_factory=DamgaPaketi)

    def to_dict(self) -> dict:
        return {
            "gorsel": self.gorsel_yolu,
            "yuz_tanima": self.yuz_tanima,
            "izin_verilen": self.izin_verilen,
            "paket": {
                "mesaj": self.paket.mesaj,
                "link": self.paket.link,
                "telefon": self.paket.telefon,
                "yonlendir": self.paket.yonlendir,
            }
        }


# ----------------------------------------------------------------
# Ana motor
# ----------------------------------------------------------------
class SylDamgaV2:
    """
    Gelismis steganografi motoru.

    Ornek kullanim:
        # Gorsel icine veri gom
        motor = SylDamgaV2()
        paket = DamgaPaketi(
            mesaj="Gizli mesaj",
            link="https://example.com",
            telefon="+90 5xx xxx xx xx",
        )
        motor.gom("foto.png", paket, sifre="Gizli123!", cikti="damgali.png")

        # Gorselden veriyi cikart
        paket2 = motor.cikart("damgali.png", sifre="Gizli123!")
        print(paket2.mesaj)
    """

    _KODLAYICILAR: dict[str, tuple] = {}
    _MAGIC = b"SYLD2"   # 5 byte magic header
    _VER   = 2

    def __init__(self, varsayilan_bit: int = 1):
        """
        varsayilan_bit: piksel basi kac bit gizlenir (1=gorunmez, 2=neredeyse gorunmez)
        """
        if varsayilan_bit not in (1, 2):
            raise SylDamgaV2Error("varsayilan_bit 1 veya 2 olmali")
        self._bit = varsayilan_bit

    # ---- AES yardimcilari ----
    @staticmethod
    def _anahtar_turet(sifre: str, salt: bytes) -> bytes:
        if not _CRYPTO:
            raise SylDamgaV2Error("pip install cryptography")
        kdf = PBKDF2HMAC(
            algorithm=_hashes.SHA256(),
            length=32, salt=salt, iterations=100000,
        )
        return kdf.derive(sifre.encode("utf-8"))

    @staticmethod
    def _sifrele(veri: bytes, sifre: str) -> bytes:
        salt  = os.urandom(16)
        nonce = os.urandom(12)
        key   = SylDamgaV2._anahtar_turet(sifre, salt)
        ciph  = AESGCM(key).encrypt(nonce, veri, None)
        return salt + nonce + ciph

    @staticmethod
    def _coz(veri: bytes, sifre: str) -> bytes:
        try:
            salt, nonce, ciph = veri[:16], veri[16:28], veri[28:]
            key = SylDamgaV2._anahtar_turet(sifre, salt)
            return AESGCM(key).decrypt(nonce, ciph, None)
        except Exception as e:
            raise SylDamgaV2Error(f"Sifre cozme basarisiz: {e}") from e

    # ---- LSB gomme ----
    def _lsb_gom(self, piksel_data: list, bit_dizisi: list) -> list:
        """Bit dizisini piksel listesine LSB ile gomer."""
        if len(bit_dizisi) > len(piksel_data) * self._bit:
            raise SylDamgaV2Error("Gorsel veri icin cok kucuk")
        yeni = list(piksel_data)
        maske = (1 << self._bit) - 1
        for i, bit_grubu in enumerate(
            bit_dizisi[j:j+self._bit]
            for j in range(0, len(bit_dizisi), self._bit)
        ):
            # bit_grubu: self._bit kadar bit
            deger = sum(b << (self._bit - 1 - k) for k, b in enumerate(bit_grubu))
            yeni[i] = (yeni[i] & ~maske) | deger
        return yeni

    def _lsb_oku(self, piksel_data: list, bit_sayisi: int) -> list:
        """Piksellerden bit_sayisi kadar bit okur."""
        maske = (1 << self._bit) - 1
        bitler = []
        for i in range((bit_sayisi + self._bit - 1) // self._bit):
            deger = piksel_data[i] & maske
            for k in range(self._bit - 1, -1, -1):
                bitler.append((deger >> k) & 1)
        return bitler[:bit_sayisi]

    @staticmethod
    def _bytes_to_bits(data: bytes) -> list:
        return [int(b) for byte in data for b in format(byte, '08b')]

    @staticmethod
    def _bits_to_bytes(bits: list) -> bytes:
        return bytes(
            int(''.join(str(b) for b in bits[i:i+8]), 2)
            for i in range(0, len(bits), 8)
        )

    # ---- Ana metotlar ----
    def gom(
        self,
        gorsel_yolu: str | Path,
        paket: DamgaPaketi,
        sifre: str = "",
        ikinci_sifre: str = "",
        cikti: str | Path | None = None,
    ) -> Path:
        """
        Gorsel icine DamgaPaketi gomer.
        Sifre verilirse AES-256-GCM ile sifreler.
        ikinci_sifre verilirse cift katmanli sifreleme.
        """
        if not _PIL:
            raise SylDamgaV2Error("pip install Pillow")

        paket.dogrula()
        veri = paket.to_bytes()

        # Cift katmanli sifreleme
        if ikinci_sifre and _CRYPTO:
            veri = self._sifrele(veri, ikinci_sifre)
        if sifre and _CRYPTO:
            veri = self._sifrele(veri, sifre)

        # Paket: [MAGIC(5)][VER(1)][UZUNLUK(4)][VERI]
        paket_bytes = (
            self._MAGIC
            + struct.pack(">B", self._VER)
            + struct.pack(">I", len(veri))
            + veri
        )
        bitler = self._bytes_to_bits(paket_bytes)

        img = Image.open(gorsel_yolu).convert("RGB")
        piksel = list(img.getdata())
        kanallar = [k for px in piksel for k in px]

        if len(bitler) > len(kanallar):
            raise SylDamgaV2Error(
                f"Gorsel veri icin cok kucuk: "
                f"{len(bitler)} bit gerekli, {len(kanallar)} bit mevcut"
            )

        yeni_kanallar = self._lsb_gom(kanallar, bitler)
        yeni_piksel = [
            tuple(yeni_kanallar[i:i+3])
            for i in range(0, len(yeni_kanallar), 3)
        ]
        yeni_img = Image.new("RGB", img.size)
        yeni_img.putdata(yeni_piksel)

        cikti_yolu = Path(cikti) if cikti else Path(gorsel_yolu).with_stem(
            Path(gorsel_yolu).stem + "_damgali"
        )
        yeni_img.save(str(cikti_yolu), format="PNG")
        return cikti_yolu

    def cikart(
        self,
        gorsel_yolu: str | Path,
        sifre: str = "",
        ikinci_sifre: str = "",
    ) -> DamgaPaketi:
        """Gorselden DamgaPaketi cikarır."""
        if not _PIL:
            raise SylDamgaV2Error("pip install Pillow")

        img = Image.open(gorsel_yolu).convert("RGB")
        piksel = list(img.getdata())
        kanallar = [k for px in piksel for k in px]

        # Once header oku: MAGIC(5) + VER(1) + UZUNLUK(4) = 10 byte = 80 bit
        header_bitler = self._lsb_oku(kanallar, 80)
        header = self._bits_to_bytes(header_bitler)

        if header[:5] != self._MAGIC:
            raise SylDamgaV2Error("Bu gorselde SylDamga verisi yok")

        uzunluk = struct.unpack(">I", header[6:10])[0]
        if uzunluk > 10 * 1024 * 1024:
            raise SylDamgaV2Error("Gecersiz veri uzunlugu")

        # Tam veriyi oku
        toplam_bit = 80 + uzunluk * 8
        tum_bitler = self._lsb_oku(kanallar, toplam_bit)
        veri = self._bits_to_bytes(tum_bitler[80:])

        # Sifre coz
        if sifre and _CRYPTO:
            veri = self._coz(veri, sifre)
        if ikinci_sifre and _CRYPTO:
            veri = self._coz(veri, ikinci_sifre)

        return DamgaPaketi.from_bytes(veri)

    # ---- dHash: gorsel parmak izi ----
    @staticmethod
    def dhash(gorsel_yolu: str | Path, boyut: int = 8) -> str:
        """
        Gorsel icin dHash parmak izi uretir.
        Benzer gorseller yakin hash degerine sahip olur.
        """
        if not _PIL:
            raise SylDamgaV2Error("pip install Pillow")
        img = Image.open(gorsel_yolu).convert("L")
        img = img.resize((boyut + 1, boyut), Image.LANCZOS)
        piksel = list(img.getdata())
        bitler = []
        for y in range(boyut):
            for x in range(boyut):
                bitler.append(
                    1 if piksel[y*(boyut+1)+x] > piksel[y*(boyut+1)+x+1] else 0
                )
        return format(int(''.join(str(b) for b in bitler), 2), f'0{boyut*boyut//4}x')

    @staticmethod
    def dhash_mesafe(h1: str, h2: str) -> int:
        """Hamming mesafesi — 0=ayni, dusuk=benzer."""
        if len(h1) != len(h2):
            raise SylDamgaV2Error("Hash uzunluklari esit olmali")
        a, b = int(h1, 16), int(h2, 16)
        return bin(a ^ b).count('1')

    # ---- Genisleme API ----
    @classmethod
    def register_codec(
        cls, name: str,
        embed_fn: Callable,
        extract_fn: Callable,
    ) -> None:
        """
        Ozel gomme algoritmasi kaydeder.
        embed_fn(gorsel, veri, **kwargs) -> gorsel
        extract_fn(gorsel, **kwargs) -> bytes
        """
        cls._KODLAYICILAR[name] = (embed_fn, extract_fn)

    def __repr__(self) -> str:
        return f"SylDamgaV2(bit={self._bit}, PIL={'✓' if _PIL else '✗'}, crypto={'✓' if _CRYPTO else '✗'})"

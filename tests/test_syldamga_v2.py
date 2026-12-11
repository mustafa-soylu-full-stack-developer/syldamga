# -*- coding: utf-8 -*-
"""SylDamga v2 temel testleri."""
import os, unittest, tempfile

try:
    from syl.syldamga_v2 import SylDamgaV2, DamgaPaketi, SylDamgaV2Error
    PIL_OK = True
    try:
        from PIL import Image
    except ImportError:
        PIL_OK = False
    AVAILABLE = True
except ImportError:
    AVAILABLE = False
    PIL_OK = False


@unittest.skipUnless(AVAILABLE, "syldamga_v2 not found")
class TestPaket(unittest.TestCase):
    def test_roundtrip(self):
        p = DamgaPaketi(mesaj="test", link="https://example.com", telefon="+90500")
        b = p.to_bytes()
        p2 = DamgaPaketi.from_bytes(b)
        self.assertEqual(p2.mesaj, "test")
        self.assertEqual(p2.link, "https://example.com")

    def test_gecersiz_link(self):
        p = DamgaPaketi(link="javascript:void(0)")
        with self.assertRaises(SylDamgaV2Error):
            p.dogrula()

    def test_uzun_mesaj(self):
        p = DamgaPaketi(mesaj="x" * 5000)
        with self.assertRaises(SylDamgaV2Error):
            p.dogrula()

    def test_bos_paket(self):
        p = DamgaPaketi()
        b = p.to_bytes()
        p2 = DamgaPaketi.from_bytes(b)
        self.assertEqual(p2.mesaj, "")


@unittest.skipUnless(PIL_OK, "Pillow not installed")
class TestSteganografi(unittest.TestCase):
    def _test_gorsel(self, w=200, h=200):
        from PIL import Image
        img = Image.new("RGB", (w, h), color=(128, 64, 32))
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
            img.save(f.name)
            return f.name

    def test_gom_cikart_sifresiz(self):
        motor = SylDamgaV2()
        src = self._test_gorsel()
        paket = DamgaPaketi(mesaj="Merhaba SylDamga v2!", link="https://syl.dev")
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as out:
            cikti = motor.gom(src, paket, cikti=out.name)
            p2 = motor.cikart(out.name)
            self.assertEqual(p2.mesaj, "Merhaba SylDamga v2!")
        os.unlink(src)

    def test_gom_cikart_sifre(self):
        motor = SylDamgaV2()
        src = self._test_gorsel(300, 300)
        paket = DamgaPaketi(mesaj="Şifreli mesaj", telefon="+905001234567")
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as out:
            motor.gom(src, paket, sifre="TestSifre123!", cikti=out.name)
            p2 = motor.cikart(out.name, sifre="TestSifre123!")
            self.assertEqual(p2.mesaj, "Şifreli mesaj")
            self.assertEqual(p2.telefon, "+905001234567")
        os.unlink(src)

    def test_yanlis_sifre(self):
        motor = SylDamgaV2()
        src = self._test_gorsel(300, 300)
        paket = DamgaPaketi(mesaj="gizli")
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as out:
            motor.gom(src, paket, sifre="dogru", cikti=out.name)
            with self.assertRaises(SylDamgaV2Error):
                motor.cikart(out.name, sifre="yanlis")
        os.unlink(src)

    def test_magic_yok(self):
        from PIL import Image
        motor = SylDamgaV2()
        img = Image.new("RGB", (100, 100), color=(0, 0, 0))
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
            img.save(f.name)
            with self.assertRaises(SylDamgaV2Error):
                motor.cikart(f.name)
        os.unlink(f.name)

    def test_dhash(self):
        src = self._test_gorsel(100, 100)
        h = SylDamgaV2.dhash(src)
        self.assertIsInstance(h, str)
        self.assertEqual(SylDamgaV2.dhash_mesafe(h, h), 0)
        os.unlink(src)


@unittest.skipUnless(AVAILABLE, "syldamga_v2 not found")
class TestGenis(unittest.TestCase):
    def test_register_codec(self):
        SylDamgaV2.register_codec(
            "dummy",
            lambda img, d, **kw: img,
            lambda img, **kw: b"",
        )
        self.assertIn("dummy", SylDamgaV2._KODLAYICILAR)


if __name__ == "__main__":
    unittest.main()

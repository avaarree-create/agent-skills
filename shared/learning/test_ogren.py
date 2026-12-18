"""~/.claude/ogrenme/ogren.py testleri."""
from __future__ import annotations

import concurrent.futures
import importlib.util
from pathlib import Path
import pytest

SPEC = importlib.util.spec_from_file_location("ogren", Path(__file__).parent / "ogren.py")
assert SPEC and SPEC.loader
ogren = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ogren)


def test_ekle_ve_idempotent(tmp_path):
    p = tmp_path / "ogrenme.toml"
    r1 = ogren.ekle(p, ad="Flyway", dal="yazilim/veri-goc", ne="Veritabanı göç aracı.", proje="Nereus", tarih="2026-12-18")
    assert r1["durum"] == "eklendi"
    ilk_bayt = p.read_text(encoding="utf-8")

    r2 = ogren.ekle(p, ad="Flyway", dal="yazilim/veri-goc", ne="Veritabanı göç aracı.", proje="Nereus", tarih="2026-12-18")
    assert r2["durum"] == "zaten_kayitli"
    assert r2["degisti"] is False
    assert p.read_text(encoding="utf-8") == ilk_bayt


def test_turkce_buyuk_kucuk_ve_esad(tmp_path):
    p = tmp_path / "ogrenme.toml"
    ogren.ekle(p, ad="İstatistiki Kalibrasyon", dal="olcum", ne="Tahmin olasılık sınaması.", esad=["Brier Score"], proje="Tersane", tarih="2026-12-18")
    r = ogren.ekle(p, ad="brier score", dal="olcum", ne="...", proje="Nereus", tarih="2026-12-18")
    assert r["durum"] == "zaten_kayitli"
    assert r["id"] == "istatistiki-kalibrasyon"
    assert len(ogren.oku(p)["kavram"]) == 1
    assert ogren.tr_norm("İSTANBUL") == "istanbul"
    assert ogren.tr_norm("ISIK") == "ısık"


def test_iso_benzerlik_engellemez_sadece_uyarir(tmp_path):
    """Astra karşı örneği: difflib('iso-27001','iso-27002') == 0.8888 bloklamamalı."""
    p = tmp_path / "ogrenme.toml"
    r1 = ogren.ekle(p, ad="ISO 27001", dal="standartlar", ne="Bilgi güvenliği yönetim standardı.", tarih="2026-12-18")
    r2 = ogren.ekle(p, ad="ISO 27002", dal="standartlar", ne="Bilgi güvenliği denetim rehberi.", tarih="2026-12-18")
    assert r1["durum"] == "eklendi"
    assert r2["durum"] == "eklendi"
    assert any("iso-27001" in u for u in r2["uyarilar"])
    assert set(ogren.oku(p)["kavram"]) == {"iso-27001", "iso-27002"}


def test_kimlik_ad_cakismasi_durur(tmp_path):
    p = tmp_path / "ogrenme.toml"
    ogren.ekle(p, ad="Alembic", dal="yazilim", ne="Python göç aracı.", tarih="2026-12-18")
    ogren.ekle(p, ad="Flyway", dal="yazilim", ne="SQL göç aracı.", tarih="2026-12-18")
    with pytest.raises(ValueError, match="çakışması"):
        ogren.ekle(p, kid="alembic", ad="Flyway", dal="yazilim", ne="çakışan", tarih="2026-12-18")


def test_dongu_ve_olmayan_ust_reddi():
    bozuk = {
        "dal": {"a": {"ad": "A", "ust": "b"}, "b": {"ad": "B", "ust": "a"}},
        "kavram": {},
    }
    hatalar = ogren.dogrula_veri(bozuk)
    assert any("döngü" in h for h in hatalar)


def test_eszamanli_ekleme_kayip_yok(tmp_path):
    p = tmp_path / "ogrenme.toml"

    def isci(i: int):
        return ogren.ekle(p, ad=f"Yontem {i}", dal="test", ne=f"Açıklama {i}", tarih="2026-12-18")

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        list(ex.map(isci, range(12)))

    veri = ogren.oku(p)
    assert len(veri["kavram"]) == 12
    assert ogren.dogrula_veri(veri) == []

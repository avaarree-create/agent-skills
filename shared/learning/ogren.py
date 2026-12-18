#!/usr/bin/env python3
"""Ortak öğrenme ağacı yazıcısı ve doğrulayıcısı (yalnız Python stdlib).

Kullanım:
  python3 ~/.claude/ogrenme/ogren.py ekle --ad "OBO Foundry" --dal "ontoloji/surumleme" --ne "..." --proje Nereus
  python3 ~/.claude/ogrenme/ogren.py ara "flyway"
  python3 ~/.claude/ogrenme/ogren.py agac
  python3 ~/.claude/ogrenme/ogren.py durum <id> ogrenildi
  python3 ~/.claude/ogrenme/ogren.py dogrula
"""
from __future__ import annotations

import argparse
import difflib
import fcntl
import os
import re
import sys
import tempfile
import tomllib
import unicodedata
from datetime import date
from pathlib import Path

VARSAYILAN_DOSYA = Path.home() / ".claude" / "ogrenme" / "ogrenme.toml"
GECERLI_DURUMLAR = ("bekliyor", "okunuyor", "ogrenildi", "elendi")
TR_KATLA = str.maketrans({"İ": "i", "I": "ı", "ı": "ı"})
TR_SLUG = str.maketrans({
    "İ": "i", "I": "i", "ı": "i",
    "Ş": "s", "ş": "s",
    "Ğ": "g", "ğ": "g",
    "Ü": "u", "ü": "u",
    "Ö": "o", "ö": "o",
    "Ç": "c", "ç": "c",
})


def tr_norm(metin: str) -> str:
    """Türkçe I/İ duyarlı, kayıpsız karşılaştırma normalleştirmesi."""
    s = unicodedata.normalize("NFKC", metin).strip()
    s = s.translate(TR_KATLA).casefold()
    return re.sub(r"\s+", " ", s)


def slugla(metin: str) -> str:
    """TOML tablo anahtarı için sabit ASCII slug."""
    s = unicodedata.normalize("NFKC", metin).strip().translate(TR_SLUG).lower()
    s = re.sub(r"[^a-z0-9_-]+", "-", s).strip("-")
    if not s:
        raise ValueError(f"Geçersiz kimlik: {metin!r}")
    return s


def _toml_str(val: str) -> str:
    escaped = val.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{escaped}"'


def _toml_list(vals: list[str]) -> str:
    return "[" + ", ".join(_toml_str(v) for v in vals) + "]"


def toml_dok(veri: dict) -> str:
    """Sabit sıralı, okunur ve deterministik TOML üretimi."""
    satirlar = [
        f"surum = {int(veri.get('surum', 1))}",
        f"not = {_toml_str(veri.get('not', 'Ortak kavram agaci: ambition, blind-council ve teach yazar.'))}",
        "",
    ]
    dallar = veri.get("dal", {})
    for dal_id in sorted(dallar):
        d = dallar[dal_id]
        satirlar.append(f"[dal.{dal_id}]")
        satirlar.append(f"ad = {_toml_str(d['ad'])}")
        if d.get("ust"):
            satirlar.append(f"ust = {_toml_str(d['ust'])}")
        satirlar.append("")

    kavramlar = veri.get("kavram", {})
    for kid in sorted(kavramlar):
        k = kavramlar[kid]
        satirlar.append(f"[kavram.{kid}]")
        satirlar.append(f"ad = {_toml_str(k['ad'])}")
        satirlar.append(f"dal = {_toml_str(k['dal'])}")
        if k.get("esad"):
            satirlar.append(f"esad = {_toml_list(list(k['esad']))}")
        satirlar.append(f"ne = {_toml_str(k['ne'])}")
        if k.get("kaynak"):
            satirlar.append(f"kaynak = {_toml_str(k['kaynak'])}")
        satirlar.append(f"durum = {_toml_str(k.get('durum', 'bekliyor'))}")
        satirlar.append(f"gorulme = {_toml_list(list(k.get('gorulme', [])))}")
        satirlar.append("")

    return "\n".join(satirlar).rstrip() + "\n"


def dogrula_veri(veri: dict) -> list[str]:
    """Döngü, eksik üst dal, eksik kavram dalı ve geçersiz durum denetimi."""
    hatalar: list[str] = []
    dallar = veri.get("dal", {})
    kavramlar = veri.get("kavram", {})

    for did, d in dallar.items():
        ust = d.get("ust")
        if ust and ust not in dallar:
            hatalar.append(f"Dal '{did}' olmayan üst dala bağlı: '{ust}'")
        gezen = set()
        cur = did
        while cur and cur in dallar:
            if cur in gezen:
                hatalar.append(f"Dal ağacında döngü: '{did}'")
                break
            gezen.add(cur)
            cur = dallar[cur].get("ust")

    for kid, k in kavramlar.items():
        if k.get("dal") not in dallar:
            hatalar.append(f"Kavram '{kid}' olmayan dala bağlı: '{k.get('dal')}'")
        if k.get("durum", "bekliyor") not in GECERLI_DURUMLAR:
            hatalar.append(f"Kavram '{kid}' geçersiz durum: '{k.get('durum')}'")

    return hatalar


def oku(yol: Path) -> dict:
    if not yol.exists():
        return {"surum": 1, "not": "Ortak kavram agaci.", "dal": {}, "kavram": {}}
    return tomllib.loads(yol.read_text(encoding="utf-8"))


def atomik_yaz(yol: Path, veri: dict) -> bool:
    """Önce doğrula, geçici kardeş dosyaya yaz, tekrar ayrıştır, atomik değiştir. Değiştiyse True."""
    hatalar = dogrula_veri(veri)
    if hatalar:
        raise ValueError("; ".join(hatalar))
    metin = toml_dok(veri)
    tomllib.loads(metin)  # sözdizimi + yinelenen anahtar denetimi

    if yol.exists() and yol.read_text(encoding="utf-8") == metin:
        return False

    yol.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".ogrenme-", suffix=".tmp", dir=yol.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(metin)
            fh.flush()
            os.fsync(fh.fileno())
        tomllib.loads(Path(tmp_name).read_text(encoding="utf-8"))
        os.replace(tmp_name, yol)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise
    return True


def _dal_zinciri_kur(dallar: dict, dal_yolu: str) -> str:
    """'ust/alt' biçimindeki dal yolunu kurar ve yaprak dal kimliğini döndürür."""
    parcalar = [p.strip() for p in dal_yolu.split("/") if p.strip()]
    if not parcalar:
        raise ValueError("Dal boş olamaz")
    ust_id = None
    for p in parcalar:
        did = slugla(p)
        if did not in dallar:
            kayit = {"ad": p}
            if ust_id:
                kayit["ust"] = ust_id
            dallar[did] = kayit
        elif ust_id and dallar[did].get("ust") not in (None, ust_id):
            raise ValueError(f"Dal çakışması: '{did}' zaten '{dallar[did].get('ust')}' altında")
        ust_id = did
    assert ust_id is not None
    return ust_id


def ekle(
    yol: Path,
    ad: str,
    dal: str,
    ne: str,
    kid: str | None = None,
    esad: list[str] | None = None,
    kaynak: str | None = None,
    proje: str = "",
    skill: str = "ambition",
    dosya: str = "",
    tarih: str | None = None,
) -> dict:
    """Kilit altında tekil kavram ekler; mevcutsa yalnız görülme ekler; benzerde yalnız uyarır."""
    yol.parent.mkdir(parents=True, exist_ok=True)
    kilit_yolu = yol.parent / f".{yol.name}.lock"
    with open(kilit_yolu, "a+", encoding="utf-8") as kilit:
        fcntl.flock(kilit.fileno(), fcntl.LOCK_EX)
        try:
            veri = oku(yol)
            dallar = veri.setdefault("dal", {})
            kavramlar = veri.setdefault("kavram", {})

            hedef_id = slugla(kid or ad)
            esad_list = [e.strip() for e in (esad or []) if e.strip()]
            aranan_adlar = {tr_norm(ad)} | {tr_norm(e) for e in esad_list}

            # 1) Mevcut eşleşmeleri bul (kimlik ve ad/eşad)
            id_es = hedef_id if hedef_id in kavramlar else None
            ad_esler = []
            for k, v in kavramlar.items():
                mevcut_adlar = {tr_norm(v["ad"])} | {tr_norm(e) for e in v.get("esad", [])}
                if aranan_adlar & mevcut_adlar:
                    ad_esler.append(k)

            if len(ad_esler) > 1 or (id_es and ad_esler and any(x != id_es for x in ad_esler)):
                raise ValueError(
                    f"Kimlik/ad çakışması: id={hedef_id!r}, eşleşenler={sorted(set([id_es] + ad_esler) - {None})}"
                )

            eslesen = id_es or (ad_esler[0] if ad_esler else None)
            t = tarih or date.today().isoformat()
            gorulme_notu = " · ".join(x for x in [proje, t, f"{skill} ({dosya})" if dosya else skill] if x)

            uyarilar: list[str] = []
            if eslesen:
                k = kavramlar[eslesen]
                mevcut_g = list(k.get("gorulme", []))
                if gorulme_notu and gorulme_notu not in mevcut_g:
                    mevcut_g.append(gorulme_notu)
                    k["gorulme"] = mevcut_g
                mevcut_e = list(k.get("esad", []))
                mevcut_norm = {tr_norm(k["ad"])} | {tr_norm(x) for x in mevcut_e}
                for yeni_e in [ad] + esad_list:
                    if tr_norm(yeni_e) not in mevcut_norm:
                        mevcut_e.append(yeni_e)
                        mevcut_norm.add(tr_norm(yeni_e))
                if mevcut_e:
                    k["esad"] = mevcut_e
                degisti = atomik_yaz(yol, veri)
                return {"durum": "zaten_kayitli", "id": eslesen, "ad": k["ad"], "degisti": degisti, "uyarilar": uyarilar}

            # 2) Benzerlik uyarısı (asla engelleyici değil: ör. iso-27001 vs iso-27002)
            for k, v in kavramlar.items():
                r_id = difflib.SequenceMatcher(None, hedef_id, k).ratio()
                r_ad = difflib.SequenceMatcher(None, tr_norm(ad), tr_norm(v["ad"])).ratio()
                if max(r_id, r_ad) >= 0.85:
                    uyarilar.append(f"olası benzer: {k} ({v['ad']})")

            yaprak_dal = _dal_zinciri_kur(dallar, dal)
            yeni_kayit: dict = {
                "ad": ad.strip(),
                "dal": yaprak_dal,
                "ne": ne.strip(),
                "durum": "bekliyor",
                "gorulme": [gorulme_notu] if gorulme_notu else [],
            }
            if esad_list:
                yeni_kayit["esad"] = esad_list
            if kaynak:
                yeni_kayit["kaynak"] = kaynak.strip()
            kavramlar[hedef_id] = yeni_kayit
            degisti = atomik_yaz(yol, veri)
            return {"durum": "eklendi", "id": hedef_id, "ad": ad.strip(), "degisti": degisti, "uyarilar": uyarilar}
        finally:
            fcntl.flock(kilit.fileno(), fcntl.LOCK_UN)


def ara(yol: Path, sorgu: str) -> list[tuple[str, dict]]:
    veri = oku(yol)
    q = tr_norm(sorgu)
    sonuc = []
    for kid, k in sorted(veri.get("kavram", {}).items()):
        havuz = " ".join([kid, k.get("ad", ""), k.get("ne", ""), " ".join(k.get("esad", []))])
        if q in tr_norm(havuz):
            sonuc.append((kid, k))
    return sonuc


def agac_metin(yol: Path) -> str:
    veri = oku(yol)
    dallar = veri.get("dal", {})
    kavramlar = veri.get("kavram", {})
    cocuklar: dict[str | None, list[str]] = {}
    for did, d in sorted(dallar.items()):
        cocuklar.setdefault(d.get("ust"), []).append(did)
    dal_kavram: dict[str, list[tuple[str, dict]]] = {}
    for kid, k in sorted(kavramlar.items()):
        dal_kavram.setdefault(k["dal"], []).append((kid, k))

    satirlar: list[str] = []

    def yaz(ust: str | None, derinlik: int) -> None:
        for did in cocuklar.get(ust, []):
            satirlar.append(f"{'  ' * derinlik}- {dallar[did]['ad']} ({did})")
            for kid, k in dal_kavram.get(did, []):
                satirlar.append(f"{'  ' * (derinlik + 1)}* {k['ad']} [{k.get('durum', 'bekliyor')}]: {k['ne']}")
            yaz(did, derinlik + 1)

    yaz(None, 0)
    return "\n".join(satirlar)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Ortak öğrenme ağacı yöneticisi")
    p.add_argument("--dosya-yolu", type=Path, default=VARSAYILAN_DOSYA)
    sub = p.add_subparsers(dest="komut", required=True)

    pe = sub.add_parser("ekle")
    pe.add_argument("--id")
    pe.add_argument("--ad", required=True)
    pe.add_argument("--dal", required=True)
    pe.add_argument("--ne", required=True)
    pe.add_argument("--esad", action="append", default=[])
    pe.add_argument("--kaynak")
    pe.add_argument("--proje", default="")
    pe.add_argument("--skill", default="ambition")
    pe.add_argument("--dosya", default="")
    pe.add_argument("--tarih")

    pa = sub.add_parser("ara")
    pa.add_argument("sorgu")

    sub.add_parser("agac")

    pd = sub.add_parser("durum")
    pd.add_argument("id")
    pd.add_argument("yeni_durum", choices=GECERLI_DURUMLAR)

    sub.add_parser("dogrula")

    args = p.parse_args(argv)
    if args.komut == "ekle":
        r = ekle(
            args.dosya_yolu, ad=args.ad, dal=args.dal, ne=args.ne,
            kid=args.id, esad=args.esad, kaynak=args.kaynak,
            proje=args.proje, skill=args.skill, dosya=args.dosya, tarih=args.tarih,
        )
        etiket = "eklendi" if r["durum"] == "eklendi" else "zaten kayıtlı"
        uyari = f" ({'; '.join(r['uyarilar'])})" if r["uyarilar"] else ""
        print(f"{etiket}: {r['ad']} [{r['id']}]{uyari}")
        return 0
    if args.komut == "ara":
        for kid, k in ara(args.dosya_yolu, args.sorgu):
            print(f"{kid} | {k['ad']} ({k['dal']}, {k.get('durum')}) — {k['ne']}")
        return 0
    if args.komut == "agac":
        print(agac_metin(args.dosya_yolu))
        return 0
    if args.komut == "durum":
        veri = oku(args.dosya_yolu)
        kid = slugla(args.id)
        if kid not in veri.get("kavram", {}):
            print(f"Bulunamadı: {kid}", file=sys.stderr)
            return 1
        veri["kavram"][kid]["durum"] = args.yeni_durum
        atomik_yaz(args.dosya_yolu, veri)
        print(f"güncellendi: {kid} → {args.yeni_durum}")
        return 0
    if args.komut == "dogrula":
        hatalar = dogrula_veri(oku(args.dosya_yolu))
        if hatalar:
            for h in hatalar:
                print(h, file=sys.stderr)
            return 1
        print("geçti")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

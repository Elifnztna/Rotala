
from pathlib import Path
import urllib.parse
import sys
import subprocess



try:
    import streamlit as st
except ModuleNotFoundError:
    st = None

if __name__ == "__main__" and (st is None or not st.runtime.exists()):
    klasor = Path(__file__).resolve().parent
    venv_python = klasor / "venv" / "Scripts" / "python.exe"
    if not venv_python.is_file():
        subprocess.run([sys.executable, "-m", "venv", str(klasor / "venv")], check=True)
    python = str(venv_python)
    if subprocess.run([python, "-m", "pip", "show", "streamlit"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode != 0:
        subprocess.run([python, "-m", "pip", "install", "-r", str(klasor / "requirements.txt")], check=True)
    subprocess.run([python, "-m", "streamlit", "run", str(Path(__file__).resolve())], cwd=klasor)
    sys.exit()

from muzeler import MUZELER, SEHIRLER, ZIYARET
from rota import filtrele, rota_olustur

TURLER = {"Fark Etmez": "Fark Etmez", "Tarih & Arkeoloji": "Tarih",
          "Sanat & Modern Müze": "Sanat", "Bilim & Teknoloji": "Bilim",
          "Açık Hava / Ören Yeri": "AcikHava"}
KLASOR = Path(__file__).parent
TEMPOLAR = {"Yarım Gün (2 durak)": 2, "Tam Gün (4 durak)": 4}



st.set_page_config(page_title="Rotala", page_icon="🏛️", layout="wide")

kenar_sol, ana, kenar_sag = st.columns([1, 8, 1], gap="small")

with ana:
    with st.container(border=True, gap="small", width="stretch"):
        st.image(str(KLASOR / "baslik.jpg"), use_container_width=True)
        with st.container(border=True):
            st.image(str(KLASOR / "sehir_baslik.jpg"), use_container_width=True)
            sehir = st.selectbox("Şehir seçiniz", SEHIRLER, index=None,
                                 placeholder="Bir şehir seçiniz...", label_visibility="collapsed")
        st.image(str(KLASOR / "tercihler.jpg"), use_container_width=True)
        sol, sag = st.columns([1, 5], gap="small", vertical_alignment="center")
        with sol:
            st.markdown("**🏛️ İlgi Alanı**")
        with sag:
            ilgi = st.radio("İlgi Alanı", list(TURLER), horizontal=True, label_visibility="collapsed")
        sol, sag = st.columns([1, 5], gap="small", vertical_alignment="center")
        with sol:
            st.markdown("**📅 Gezi Süresi**")
        with sag:
            tempo = st.radio("Gezi Süresi", list(TEMPOLAR), horizontal=True, index=1, label_visibility="collapsed")
        sol, sag = st.columns([2, 4], gap="small", vertical_alignment="center")
        with sol:
            st.markdown("**🎟️ Yalnızca MüzeKart'ın geçerli olduğu mekânlar**")
        with sag:
            sadece_kart = st.toggle("Yalnızca MüzeKart'ın geçerli olduğu mekânlar", label_visibility="collapsed")
        olustur = st.button("🗺️ Rota Oluştur", type="primary", use_container_width=True)
        if olustur and sehir is None:
            st.warning("Lütfen bir şehir seçiniz.")
            olustur = False

secim = (sehir, ilgi, tempo, sadece_kart)


if st.session_state.get("secim") != secim:
    st.session_state.secim = secim
    st.session_state.rota = []
    st.session_state.mesaj = ""

uygunlar = filtrele(MUZELER, sehir, TURLER[ilgi], sadece_kart) if sehir else []
durak_sayisi = TEMPOLAR[tempo]


if olustur:
    yeni = rota_olustur(uygunlar, durak_sayisi, [])
    st.session_state.rota = yeni
    st.session_state.mesaj = "" if yeni else "Bu kriterlere uygun mekân bulunamadı."

if st.session_state.mesaj:
    st.warning(st.session_state.mesaj)

rota = st.session_state.rota
if rota:
    st.divider()
    st.header(f"{sehir} Rotan")

    st.write(" → ".join(m["ad"] for m in rota))

    if len(rota) < durak_sayisi:
        st.info(f"Bu kriterlere uygun {len(rota)} durak bulundu.")

    farkli_semtler = []
    for m in rota:
        if m["semt"] not in farkli_semtler:
            farkli_semtler.append(m["semt"])
    if len(farkli_semtler) > 1:
        st.caption("Duraklar farklı bölgelerde olabilir; yola çıkmadan haritadan mesafeye bakın.")

    for sira, m in enumerate(rota, start=1):
        with st.container(border=True):
            st.subheader(f"{sira}. Durak: {m['ad']}")
            arama = m["ad"] + " " + m["sehir"] + " dış cephe giriş"
            adres = "https://www.google.com/search?tbm=isch&q=" + urllib.parse.quote(arama)
            st.link_button("Dış Görünüm Fotoğraflarını Ara", adres)
            st.write(m["aciklama"])

            if m["kart"] == "Geçerli":
                kart_yazisi = "✅ MüzeKart geçerli"
            elif m["kart"] == "Ücretsiz":
                kart_yazisi = "🆓 Ücretsiz giriş"
            elif m["kart"] == "Geçmez":
                kart_yazisi = "🎟️ Ayrı bilet / MüzeKart geçmez"
            else:
                kart_yazisi = "🎟️ Giriş Bilgisi: Ziyaret bağlantısından kontrol edin."
            st.write(f"📍 {m['semt']}  |  {kart_yazisi}")
            kaynak = ZIYARET.get(m["ad"], ("", "", ""))[2]
            if not kaynak:
                sorgu = urllib.parse.quote(m["ad"] + " " + m["sehir"] + " ziyaret günleri açılış kapanış saatleri")
                kaynak = "https://www.google.com/search?q=" + sorgu
            st.link_button("Güncel Ziyaret Günleri ve Saatleri", kaynak)

st.divider()
st.caption("Giriş koşulları değişebilir. Gitmeden önce muze.gov.tr veya mekânın resmî "
           "sitesinden kontrol edin.")

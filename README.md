# Little Happiness for You 💛 — Nailong Happy Therapy

Website hiburan & penyemangat berbasis **Streamlit** (UI custom HTML/CSS/JS, tanpa tampilan default Streamlit).
Semua tombol berfungsi, musik tetap jalan antarbagian (satu halaman, satu pemutar), dan tidak ada broken asset:
kalau aset Nailong belum ada, otomatis dipakai **Nailong SVG animasi** bawaan; kalau MP3 belum ada, dipakai **musik sintetis** bawaan.

## Jalankan lokal
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy ke Streamlit Community Cloud
1. Upload folder ini ke repository GitHub (publik atau privat).
2. Buka https://share.streamlit.io → **New app** → pilih repo & branch.
3. Main file path: `app.py` → **Deploy**.
4. Kirim link `https://xxxx.streamlit.app` ke pacarmu 💛

## Aset yang perlu kamu masukkan sendiri (opsional)
Taruh di `assets/gifs/` (atau `images/`, `animations/`), format `.gif`, `.webp`, atau `.png`.
Nama file = nama pose, otomatis menggantikan placeholder:

| File | Dipakai untuk |
|------|---------------|
| `idle` | diam / napas |
| `wave` | melambai (hero, footer) |
| `jump` | melompat kegirangan |
| `dance` | menari |
| `spin` | berputar |
| `sleep` | tidur |
| `cry` | menangis lucu / ngambek |
| `hug` | memeluk |
| `flower` | membawa bunga (bagian pesan spesial) |
| `happy` | senang |
| `cheer` | memberi semangat / love terbang |
| `funny` | ekspresi lucu |

Pose yang tidak kamu sediakan tetap memakai placeholder, jadi boleh mengganti sebagian saja.

**Musik:** taruh file `.mp3` bebas lisensi di `assets/music/` (urut abjad; nama file jadi judul lagu).
Disarankan total < 15 MB agar loading cepat. Pastikan kamu punya izin memakai aset Nailong dan musiknya.

## Struktur
```
app.py            # entry point Streamlit, merakit halaman
components/       # hero, motivation, nailong_animation, surprise, music_player, special_message, common
styles/main.css   # semua styling & animasi
styles/main.js    # interaksi, confetti, hati, modal, music player
assets/           # gambar, gif, animasi, musik milikmu
```
Ingin ubah kata-kata? Edit daftar teks di `components/motivation.py`, `surprise.py`, dan `special_message.py`.

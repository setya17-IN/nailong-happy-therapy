from .common import nailong

LETTERS = [
    "Hai sayang 💌\n\nKalau kamu lagi baca ini, berarti kamu lagi butuh peluk. Maaf aku nggak bisa ada di sebelahmu sekarang, jadi aku titip semua sayangku lewat Nailong.\n\nKamu hebat bukan karena nilaimu, tapi karena kamu nggak pernah berhenti mencoba. Aku selalu bangga sama kamu. 💛",
    "Untuk kamu yang paling aku sayang 💗\n\nHari yang berat pasti lewat. Dan setiap kali kamu capek, ingat ya: ada satu orang di dunia ini yang akan selalu menunggu kamu bercerita, apapun ceritanya.",
]
COMPLIMENTS = [
    "Kamu cantik banget, bahkan matahari perlu sunscreen kalau berhadapan sama kamu. ☀️",
    "Senyummu itu lebih ampuh dari kopi: bikin hariku langsung melek dan semangat! ☕",
    "Otakmu pintar, hatimu baik. Itu kombinasi yang jarang banget, kamu paket lengkap! 🎁",
    "Kamu itu alasan kenapa hari Senin jadi lebih bisa ditoleransi. 🌷",
    "Kalau kamu jadi bintang, aku rela jadi astronom seumur hidup. ✨",
    "Kamu kuat banget, bahkan saat kamu merasa nggak kuat sama sekali. 💪",
]
FORTUNES = [
    "Ramalan hari ini: kamu akan mendapatkan kebahagiaan, rezeki, dan kemungkinan besar akan diganggu Nailong. 🔮",
    "Ramalan Nailong: dalam 24 jam ke depan kamu akan tersenyum tanpa alasan jelas. Itu normal, jangan panik. 😌",
    "Bintang-bintang bilang: nilai kamu akan naik, mood kamu akan naik, berat badan... Nailong nggak berani komentar. 😂",
    "Ramalan: akan ada makanan enak datang ke hidupmu hari ini. Kalau belum datang, minta aku jemput. 🍜",
    "Nailong melihat masa depanmu: cerah, penuh pelukan, dan sedikit remedial yang pasti lulus! 🌈",
]
JOKES = [
    "Kenapa buku matematika sedih? Karena dia punya banyak masalah. 📚😂",
    "Ayam apa yang paling rajin? Ayam belajar... eh, ayam-bisius! 🐔",
    "Kenapa kulkas nggak pernah ikut ujian? Karena dia sudah 'cool', tinggal nunggu 'freezer'-nya lulus. 🧊",
    "Hewan apa yang nilainya selalu bagus? Kuda... soalnya 'kuda-nya' (kudanya) selalu di depan! 🐴",
    "Kenapa Nailong nggak pernah kesepian? Karena di mana ada kuning-kuning, di situ ada kamu. 💛",
    "Apa bedanya kamu dan WiFi? Kalau WiFi hilang aku panik, kalau kamu hilang aku... lebih panik lagi. 📶",
    "Kenapa pensil sedih? Karena hidupnya penuh 'hapus-an' dan tetap harus runcing lagi. ✏️",
]


def data():
    return {"letters": LETTERS, "compliments": COMPLIMENTS, "fortunes": FORTUNES, "jokes": JOKES}


def html():
    btns = [("letter", "Buka Surat Rahasia 💌"), ("compliment", "Pujian Hari Ini 🌷"),
            ("fortune", "Ramalan Nailong 🔮"), ("hug", "Peluk Virtual 🤗"),
            ("joke", "Bikin Aku Ketawa 😂")]
    b = "".join(f'<button class="btn" data-s="{k}">{t}</button>' for k, t in btns)
    return f"""
<section id="surprise" class="sec">
  <h2>COBA PENCET, ADA KEJUTAN NIH! 🎁</h2>
  <div class="row">{b}</div>
</section>
<div class="modal" id="modal" role="dialog" aria-modal="true">
  <div class="mbox">
    <button class="x" id="m-close" aria-label="Tutup">✕</button>
    {nailong("happy", "sm")}
    <h3 id="m-title"></h3>
    <div id="m-body"></div>
  </div>
</div>"""

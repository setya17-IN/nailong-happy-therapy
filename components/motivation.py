from .common import nailong

MESSAGES = [
    "Nilaimu boleh kecil, tapi harga dirimu jangan ikut mengecil. Kamu itu limited edition, bukan barang diskonan! 😭",
    "Nilai jelek itu cuma angka, bukan penentu masa depan. Bahkan kalkulator juga pernah salah pencet kok! 😂",
    "Jangan sedih yaa, kalau nilai kamu belum sesuai harapan, setidaknya kamu masih berhasil membuat aku jatuh cinta setiap hari. ❤️",
    "Ingat! Kamu bukan gagal, kamu cuma sedang menjalani episode filler sebelum menjadi karakter utama yang sukses!",
    "Kalau nilai bisa diperbaiki, berarti masih ada kesempatan. Kalau aku? Udah terlanjur sayang, nggak bisa di-reset! 🤣",
    "Jangan bandingkan dirimu dengan orang lain. Bahkan Nailong aja jalannya pelan-pelan, tapi tetap sampai tujuan.",
    "Hari ini boleh nangis, besok kita bangkit lagi. Tapi jangan lupa makan, nanti yang remedial bukan cuma nilai, tapi kesehatan juga! 😂",
]


def data():
    return {"motivations": MESSAGES}


def html():
    cards = "".join(f'<div class="card rv mcard">{m}</div>' for m in MESSAGES)
    return f"""
<section id="motivasi" class="sec">
  <h2>EH, JANGAN SEDIH TERUS DONG! 🥺</h2>
  <div class="grid">{cards}</div>
  <div class="card out" id="mot-out">
    {nailong("idle", "md", "mot-nl")}
    <p id="mot-text">Pencet tombol di bawah, nanti Nailong kasih semangat! 💛</p>
  </div>
  <button class="btn big" id="mot-btn">Kasih Aku Semangat Lagi!</button>
</section>"""

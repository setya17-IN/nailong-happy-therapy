from .common import nailong

LINES = [
    "Sayanggg, jangan sedih lagi yaaa.",
    "Aku tahu kamu mungkin kecewa sama hasil yang kamu dapat hari ini. Tapi tolong jangan pernah berpikir kalau satu nilai bisa menentukan seberapa hebat dirimu.",
    "Kamu sudah berusaha, dan aku bangga sama kamu.",
    "Kalau hari ini belum berhasil, nggak apa-apa. Masih ada hari esok untuk mencoba lagi.",
    "Jangan terlalu keras sama diri sendiri, ya.",
    "Aku nggak butuh kamu selalu sempurna. Aku cuma ingin kamu tetap semangat, tetap bahagia, dan jangan menyerah sama impianmu.",
    "Kalau dunia lagi nggak ramah sama kamu, ingat masih ada aku yang selalu mau mendukung kamu.",
    "<b>I LOVE YOUUU! 💗</b>",
]
HEART = """<svg class="heartchar" viewBox="0 0 100 90"><path d="M50 85 C5 50 5 15 28 10 C40 8 48 16 50 24 C52 16 60 8 72 10 C95 15 95 50 50 85Z" fill="#FF8FB8" stroke="#E5588F" stroke-width="3"/>
<circle cx="38" cy="38" r="4" fill="#3b2a1a"/><circle cx="62" cy="38" r="4" fill="#3b2a1a"/>
<ellipse cx="30" cy="48" rx="6" ry="4" fill="#fff" opacity=".6"/><ellipse cx="70" cy="48" rx="6" ry="4" fill="#fff" opacity=".6"/>
<path d="M43 50 Q50 58 57 50" fill="none" stroke="#3b2a1a" stroke-width="3" stroke-linecap="round"/></svg>"""


def html():
    lines = "".join(f'<p class="ln">{l}</p>' for l in LINES)
    return f"""
<section id="special" class="sec">
  <h2>ADA SESUATU YANG MAU AKU BILANG...</h2>
  {nailong("flower", "md")}
  <div class="card letter">{lines}</div>
  <button class="btn big" id="hug-btn">Peluk Jauh Dulu! 🤗</button>
</section>
<div class="modal" id="hugov">
  <div class="mbox">
    <button class="x" id="hug-x" aria-label="Tutup">✕</button>
    <div class="hugpair">{nailong("hug", "md")}{HEART}</div>
    <h3>Sending you 1000 virtual hugs! 💛</h3>
  </div>
</div>"""

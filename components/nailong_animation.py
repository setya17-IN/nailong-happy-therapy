from .common import nailong

CHIPS = [("dance", "Dancing 💃"), ("jump", "Jumping 🦘"), ("spin", "Spinning 🌀"),
         ("sleep", "Sleeping 😴"), ("happy", "Happy 😊"), ("cheer", "Flying hearts 💗"),
         ("funny", "Funny 🤪")]


def html():
    chips = "".join(f'<button class="chip" data-chip="{p}">{t}</button>' for p, t in CHIPS)
    return f"""
<section id="happy" class="sec">
  <h2>SEKARANG WAKTUNYA HAPPY-HAPPY! 🦖</h2>
  <div class="card stage">
    {nailong("idle", "lg", "ent-nl")}
    <p class="cap" id="ent-cap">Ayo main sama Nailong!</p>
  </div>
  <div class="row">
    <button class="btn" data-ent="dance">Joget Dong! 💃</button>
    <button class="btn" data-ent="hug">Peluk Aku! 🤗</button>
    <button class="btn" data-ent="love">Kasih Aku Love! ❤️</button>
    <button class="btn" data-ent="cry">Jangan Ngambek! 😭</button>
    <button class="btn rainbow-btn" id="happy-btn" data-ent="happy">Mode Bahagia! 🌈</button>
  </div>
  <div class="row chips">{chips}</div>
</section>"""

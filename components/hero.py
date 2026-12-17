from .common import nailong


def html():
    return f"""
<section id="hero" class="sec hero">
  <p class="warn rv">WARNING: Website ini mengandung 100% kelucuan dan sedikit kegilaan.</p>
  <h1 class="split">HALOOO KAMUUU!! 🥺💗</h1>
  <p class="sub rv">Katanya hari ini kamu lagi sedih? Sini, Nailong punya sesuatu buat kamu!</p>
  {nailong("wave", "xl", "hero-nl")}
  <button class="btn big" id="hero-btn">Klik Aku Dong! 💛</button>
</section>"""

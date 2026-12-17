"""Little Happiness for You 💛 — Nailong Happy Therapy (Streamlit)."""
import json
import streamlit as st
import streamlit.components.v1 as stc

from components import (hero, motivation, nailong_animation, surprise,
                        music_player, special_message)
from components.common import ROOT, asset_map, music_list, nailong

st.set_page_config(page_title="Little Happiness for You 💛", page_icon="💛", layout="wide",
                   initial_sidebar_state="collapsed")

st.markdown("""<style>
#MainMenu,header,footer,[data-testid=stHeader],[data-testid=stToolbar]{display:none!important}
.stApp{background:#FFF8E6}
.block-container{padding:0!important;max-width:100%!important}
div[data-testid=stVerticalBlock]{gap:0!important}
iframe{border:0;display:block;width:100%;height:100vh!important;height:100dvh!important}
</style>""", unsafe_allow_html=True)

FONTS = ("https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&"
         "family=Quicksand:wght@500;700&display=swap")

TEMPLATE = """<!doctype html><html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="%%FONTS%%"><style>%%CSS%%</style></head><body>
<div id="loader"><div class="lw">%%LOADNL%%<p>Nailong lagi siap-siap...</p></div></div>
<div id="bg"></div><canvas id="fx"></canvas>
%%BODY%%
<footer class="foot">%%FOOTNL%%<p class="fm">Made with Love, Just for You 💛</p>
<p>Remember, you're more than your grades.</p></footer>
%%PLAYER%%
<script>window.DATA=%%DATA%%;</script><script>%%JS%%</script></body></html>"""


@st.cache_data(show_spinner="Nailong lagi nyiapin kejutan... 💛")
def build_page() -> str:
    data = {"assets": asset_map(), "music": music_list(),
            **motivation.data(), **surprise.data()}
    body = "".join(m.html() for m in (hero, motivation, nailong_animation,
                                      surprise, special_message))
    page = TEMPLATE
    for key, val in {
        "%%FONTS%%": FONTS,
        "%%CSS%%": (ROOT / "styles" / "main.css").read_text(encoding="utf-8"),
        "%%JS%%": (ROOT / "styles" / "main.js").read_text(encoding="utf-8"),
        "%%LOADNL%%": nailong("jump", "sm"),
        "%%FOOTNL%%": nailong("wave", "xs"),
        "%%PLAYER%%": music_player.html(),
        "%%BODY%%": body,
        "%%DATA%%": json.dumps(data, ensure_ascii=False).replace("</", "<\\/"),
    }.items():
        page = page.replace(key, val)
    return page


stc.html(build_page(), height=900, scrolling=True)

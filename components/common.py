"""Helper bersama: loader aset, SVG Nailong placeholder, helper HTML."""
import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
POSES = ["idle", "wave", "jump", "dance", "spin", "sleep", "cry", "hug",
         "flower", "happy", "cheer", "funny"]
MIME = {".gif": "image/gif", ".png": "image/png", ".webp": "image/webp",
        ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".mp3": "audio/mpeg"}


def _uri(path: pathlib.Path) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode()
    return f"data:{MIME[path.suffix.lower()]};base64,{b64}"


def asset_map() -> dict:
    """Cari aset Nailong asli: assets/{gifs,images,animations}/<pose>.<gif|png|webp>.
    Kalau tidak ada, JS memakai Nailong SVG placeholder bawaan."""
    found = {}
    for pose in POSES:
        for folder in ("gifs", "animations", "images"):
            for ext in (".gif", ".webp", ".png"):
                p = ROOT / "assets" / folder / f"{pose}{ext}"
                if p.exists() and pose not in found:
                    found[pose] = _uri(p)
    return found


def music_list() -> list:
    """Semua .mp3 di assets/music (urut abjad). Kosong = pakai musik sintetis bawaan."""
    return [{"name": p.stem.replace("_", " ").replace("-", " "), "src": _uri(p)}
            for p in sorted((ROOT / "assets" / "music").glob("*.mp3"))]


SVG = """<svg class="nl-svg" viewBox="0 0 200 230" xmlns="http://www.w3.org/2000/svg">
<ellipse cx="100" cy="220" rx="56" ry="8" fill="#5a3e2b" opacity=".1"/>
<g stroke="#E9A800" stroke-width="3" fill="#FFD95A">
<path d="M150 172 Q192 176 186 140 Q176 164 150 158Z"/>
<ellipse cx="72" cy="206" rx="21" ry="11"/><ellipse cx="128" cy="206" rx="21" ry="11"/>
<ellipse cx="100" cy="150" rx="58" ry="60"/>
<ellipse cx="100" cy="164" rx="36" ry="38" fill="#FFF3C4" stroke="none"/>
<g class="armL"><ellipse cx="45" cy="150" rx="12" ry="23" transform="rotate(18 45 150)"/></g>
<g class="armR"><ellipse cx="155" cy="150" rx="12" ry="23" transform="rotate(-18 155 150)"/></g>
<circle cx="52" cy="48" r="13"/><circle cx="148" cy="48" r="13"/>
<circle cx="100" cy="84" r="56"/>
<path d="M100 30 Q84 4 106 8 Q120 13 108 27" fill="none" stroke-width="5" stroke-linecap="round"/>
</g>
<g class="eo" fill="#3b2a1a"><circle cx="76" cy="86" r="7"/><circle cx="124" cy="86" r="7"/>
<circle cx="74" cy="83" r="2.5" fill="#fff"/><circle cx="122" cy="83" r="2.5" fill="#fff"/></g>
<g class="ec" fill="none" stroke="#3b2a1a" stroke-width="4" stroke-linecap="round">
<path d="M67 88 Q76 77 85 88"/><path d="M115 88 Q124 77 133 88"/></g>
<ellipse cx="62" cy="102" rx="10" ry="6" fill="#FF9EC4" opacity=".7"/>
<ellipse cx="138" cy="102" rx="10" ry="6" fill="#FF9EC4" opacity=".7"/>
<path class="ms" d="M90 100 Q100 111 110 100" fill="none" stroke="#3b2a1a" stroke-width="3.5" stroke-linecap="round"/>
<g class="mo"><path d="M88 99 Q100 124 112 99Z" fill="#7a2d3a"/><ellipse cx="100" cy="111" rx="7" ry="4" fill="#FF8FA8"/></g>
<ellipse class="tongue" cx="108" cy="110" rx="6" ry="8" fill="#FF8FA8"/>
<g class="tear" fill="#7ad0ff"><ellipse cx="70" cy="108" rx="4" ry="8"/><ellipse cx="130" cy="108" rx="4" ry="8"/></g>
<text class="zzz" x="146" y="34" font-size="26" font-weight="800" fill="#7aa7ff">Z z z</text>
<g class="flower"><path d="M150 176 L150 205" stroke="#5DBB63" stroke-width="4"/>
<g fill="#FF9EC4"><circle cx="150" cy="166" r="8"/><circle cx="141" cy="174" r="8"/><circle cx="159" cy="174" r="8"/><circle cx="144" cy="162" r="8"/><circle cx="156" cy="162" r="8"/></g>
<circle cx="150" cy="170" r="6" fill="#FFE66D"/></g>
</svg>"""


def nailong(pose="idle", cls="", id_=""):
    ident = f' id="{id_}"' if id_ else ""
    return (f'<div class="nl {cls}" data-pose="{pose}"{ident}>{SVG}'
            f'<img class="nl-img" alt="Nailong" style="display:none"></div>')

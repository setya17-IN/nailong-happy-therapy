def html():
    return """
<div class="player" id="player">
  <button id="pp" aria-label="Play atau pause">▶</button>
  <button id="nx" aria-label="Lagu berikutnya">⏭</button>
  <div class="tname" id="tname">🎵 Tekan ▶ untuk musik</div>
  <div class="eq" id="eq"><i></i><i></i><i></i><i></i></div>
  <span class="vi">🔊</span><input id="vol" type="range" min="0" max="100" value="60" aria-label="Volume">
  <audio id="aud" preload="none"></audio>
</div>"""

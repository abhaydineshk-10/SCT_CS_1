"""
app.py
------
Caesar Cipher — Python HTTP server (stdlib only, no Flask/Django needed).

Run:
    python app.py

Then open your browser at:
    http://localhost:8080
"""

import json
import os
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse

from src.cipher import encrypt, decrypt, brute_force, get_cipher_map

HOST = "localhost"
PORT = 8080

# ── Inline HTML (no external file needed) ─────────────────────────────────────

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Caesar Cipher — SkillCraft Technology</title>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Syne:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  :root {
    --bg:        #080b10;
    --surface:   #0e1219;
    --surface2:  #141a24;
    --border:    #1e2733;
    --border2:   #2a3545;
    --green:     #00ff88;
    --green-dim: #00cc6a;
    --red:       #ff4d6a;
    --red-dim:   #cc3355;
    --blue:      #4da6ff;
    --text:      #e2eaf4;
    --text-sec:  #6b7e99;
    --text-dim:  #3a4a5c;
    --mono:      'JetBrains Mono', monospace;
    --sans:      'Syne', sans-serif;
  }
  html, body { min-height: 100vh; background: var(--bg); color: var(--text); font-family: var(--sans); overflow-x: hidden; }
  body::before {
    content: ''; position: fixed; inset: 0;
    background-image: linear-gradient(var(--border) 1px, transparent 1px), linear-gradient(90deg, var(--border) 1px, transparent 1px);
    background-size: 40px 40px; opacity: 0.35; pointer-events: none; z-index: 0;
  }
  .wrap { position: relative; z-index: 1; max-width: 720px; margin: 0 auto; padding: 40px 24px 60px; }

  /* header */
  header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 36px; padding-bottom: 20px; border-bottom: 1px solid var(--border); }
  .logo { display: flex; align-items: center; gap: 12px; }
  .logo-icon { width: 38px; height: 38px; background: var(--green); border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 15px; color: var(--bg); font-weight: 700; flex-shrink: 0; }
  .logo-text h1 { font-size: 18px; font-weight: 700; letter-spacing: -0.3px; line-height: 1; }
  .logo-text span { font-size: 11px; color: var(--text-sec); font-family: var(--mono); }
  .version { font-family: var(--mono); font-size: 11px; color: var(--text-sec); border: 1px solid var(--border2); padding: 4px 10px; border-radius: 20px; }

  /* cards */
  .card { background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 20px 22px; margin-bottom: 14px; transition: border-color .2s; }
  .card:focus-within { border-color: var(--border2); }
  .card-label { font-family: var(--mono); font-size: 10px; font-weight: 600; letter-spacing: 1.5px; color: var(--text-sec); text-transform: uppercase; margin-bottom: 10px; display: flex; align-items: center; gap: 8px; }
  .card-label .dot { width: 6px; height: 6px; border-radius: 50%; background: var(--green); box-shadow: 0 0 6px var(--green); display: inline-block; }

  /* textarea */
  textarea { width: 100%; background: var(--surface2); border: 1px solid var(--border); border-radius: 8px; color: var(--text); font-family: var(--mono); font-size: 13px; line-height: 1.7; padding: 12px 14px; resize: vertical; min-height: 90px; outline: none; transition: border-color .2s, box-shadow .2s; }
  textarea:focus { border-color: var(--green); box-shadow: 0 0 0 3px rgba(0,255,136,.07); }
  textarea::placeholder { color: var(--text-dim); }
  textarea.output-box { cursor: default; color: var(--green); border-color: rgba(0,255,136,.2); background: rgba(0,255,136,.03); }
  textarea.output-box.decrypt-mode { color: var(--red); border-color: rgba(255,77,106,.2); background: rgba(255,77,106,.03); }

  /* shift */
  .shift-row { display: flex; align-items: center; gap: 16px; margin-top: 6px; }
  .shift-num { font-family: var(--mono); font-size: 28px; font-weight: 700; color: var(--green); min-width: 42px; text-align: center; line-height: 1; text-shadow: 0 0 20px rgba(0,255,136,.4); transition: color .2s, text-shadow .2s; }
  .shift-num.decrypt-mode { color: var(--red); text-shadow: 0 0 20px rgba(255,77,106,.4); }
  input[type=range] { flex: 1; height: 4px; -webkit-appearance: none; appearance: none; background: var(--border2); border-radius: 4px; outline: none; cursor: pointer; }
  input[type=range]::-webkit-slider-thumb { -webkit-appearance: none; width: 18px; height: 18px; border-radius: 50%; background: var(--green); box-shadow: 0 0 8px rgba(0,255,136,.5); transition: transform .15s, box-shadow .15s; }
  input[type=range]:hover::-webkit-slider-thumb { transform: scale(1.2); box-shadow: 0 0 14px rgba(0,255,136,.7); }
  input[type=range]::-moz-range-thumb { width: 18px; height: 18px; border-radius: 50%; border: none; background: var(--green); box-shadow: 0 0 8px rgba(0,255,136,.5); }
  .shift-ticks { display: flex; justify-content: space-between; font-family: var(--mono); font-size: 10px; color: var(--text-dim); margin-top: 6px; padding: 0 2px; }

  /* buttons */
  .btn-row { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px; margin-bottom: 14px; }
  .btn { display: flex; align-items: center; justify-content: center; gap: 8px; padding: 13px 10px; border: 1px solid transparent; border-radius: 10px; font-family: var(--mono); font-size: 12px; font-weight: 600; letter-spacing: .5px; cursor: pointer; transition: all .18s; outline: none; white-space: nowrap; }
  .btn-encrypt { background: rgba(0,255,136,.12); border-color: rgba(0,255,136,.35); color: var(--green); }
  .btn-encrypt:hover { background: rgba(0,255,136,.2); border-color: var(--green); box-shadow: 0 0 18px rgba(0,255,136,.2); transform: translateY(-1px); }
  .btn-decrypt { background: rgba(255,77,106,.1); border-color: rgba(255,77,106,.3); color: var(--red); }
  .btn-decrypt:hover { background: rgba(255,77,106,.18); border-color: var(--red); box-shadow: 0 0 18px rgba(255,77,106,.2); transform: translateY(-1px); }
  .btn-brute { background: rgba(77,166,255,.1); border-color: rgba(77,166,255,.3); color: var(--blue); }
  .btn-brute:hover { background: rgba(77,166,255,.18); border-color: var(--blue); box-shadow: 0 0 18px rgba(77,166,255,.2); transform: translateY(-1px); }
  .btn:active { transform: translateY(0) !important; }

  /* output */
  .output-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px; }
  .output-badge { font-family: var(--mono); font-size: 10px; font-weight: 600; letter-spacing: 1.2px; text-transform: uppercase; padding: 3px 10px; border-radius: 20px; border: 1px solid rgba(0,255,136,.3); color: var(--green); background: rgba(0,255,136,.07); transition: all .2s; }
  .output-badge.decrypt-mode { border-color: rgba(255,77,106,.3); color: var(--red); background: rgba(255,77,106,.07); }
  .copy-btn { font-family: var(--mono); font-size: 11px; color: var(--text-sec); background: var(--surface2); border: 1px solid var(--border2); border-radius: 6px; padding: 5px 12px; cursor: pointer; transition: all .15s; }
  .copy-btn:hover { color: var(--text); border-color: var(--text-sec); }
  .copy-btn.copied { color: var(--green); border-color: var(--green); }

  /* cipher map */
  .map-scroll { overflow-x: auto; margin-top: 8px; padding-bottom: 4px; }
  .map-scroll::-webkit-scrollbar { height: 4px; }
  .map-scroll::-webkit-scrollbar-thumb { background: var(--border2); border-radius: 2px; }
  .cipher-map { display: flex; gap: 3px; min-width: max-content; }
  .map-cell { display: flex; flex-direction: column; align-items: center; gap: 3px; width: 22px; }
  .map-plain { font-family: var(--mono); font-size: 10px; color: var(--text-sec); line-height: 1; }
  .map-arrow { font-size: 8px; color: var(--text-dim); line-height: 1; }
  .map-cipher { font-family: var(--mono); font-size: 11px; font-weight: 700; color: var(--green); line-height: 1; transition: color .2s; }
  .map-cipher.decrypt-mode { color: var(--red); }

  /* brute force */
  .brute-panel { display: none; animation: slideIn .25s ease; }
  .brute-panel.active { display: block; }
  @keyframes slideIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
  .brute-list { max-height: 260px; overflow-y: auto; border: 1px solid var(--border); border-radius: 8px; margin-top: 10px; }
  .brute-list::-webkit-scrollbar { width: 4px; }
  .brute-list::-webkit-scrollbar-thumb { background: var(--border2); border-radius: 2px; }
  .brute-item { display: flex; align-items: center; border-bottom: 1px solid var(--border); transition: background .15s; }
  .brute-item:last-child { border-bottom: none; }
  .brute-item:hover { background: var(--surface2); }
  .brute-shift { font-family: var(--mono); font-size: 11px; font-weight: 700; color: var(--blue); background: var(--surface2); padding: 10px 14px; min-width: 72px; border-right: 1px solid var(--border); flex-shrink: 0; }
  .brute-text { font-family: var(--mono); font-size: 12px; color: var(--text); padding: 10px 14px; flex: 1; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .brute-copy { font-family: var(--mono); font-size: 10px; color: var(--text-sec); background: none; border: 1px solid var(--border2); border-radius: 5px; padding: 4px 10px; margin-right: 10px; cursor: pointer; flex-shrink: 0; transition: all .15s; }
  .brute-copy:hover { color: var(--blue); border-color: var(--blue); }

  /* spinner */
  .spinner { display: none; width: 14px; height: 14px; border: 2px solid transparent; border-top-color: currentColor; border-radius: 50%; animation: spin .6s linear infinite; }
  .spinner.active { display: inline-block; }
  @keyframes spin { to { transform: rotate(360deg); } }

  /* footer */
  footer { margin-top: 32px; padding-top: 18px; border-top: 1px solid var(--border); display: flex; align-items: center; justify-content: space-between; font-family: var(--mono); font-size: 10px; color: var(--text-dim); }

  /* toast */
  .toast { position: fixed; bottom: 28px; left: 50%; transform: translateX(-50%) translateY(20px); background: var(--surface); border: 1px solid var(--green); color: var(--green); font-family: var(--mono); font-size: 12px; padding: 10px 20px; border-radius: 8px; opacity: 0; pointer-events: none; transition: all .25s; box-shadow: 0 0 20px rgba(0,255,136,.15); z-index: 999; }
  .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }
  .toast.error { border-color: var(--red); color: var(--red); box-shadow: 0 0 20px rgba(255,77,106,.15); }

  @keyframes flash { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: translateY(0); } }
  .flash { animation: flash .2s ease; }

  @media (max-width: 500px) {
    .btn-row { grid-template-columns: 1fr; }
    .btn { padding: 12px; }
  }
</style>
</head>
<body>
<div class="wrap">

  <header>
    <div class="logo">
      <div class="logo-icon">CC</div>
      <div class="logo-text">
        <h1>Caesar Cipher</h1>
        <span>SkillCraft Technology Internship</span>
      </div>
    </div>
    <span class="version">v1.0.0</span>
  </header>

  <div class="card">
    <div class="card-label"><span class="dot"></span>Input Message</div>
    <textarea id="inputBox" placeholder="Type your message here..." rows="4" spellcheck="false"></textarea>
    <div id="inputHint" style="margin-top:8px;font-family:var(--mono);font-size:10px;color:var(--text-dim);">
      ↑ Type a plain-text message, then click <strong style="color:var(--green)">Encrypt</strong>
    </div>
  </div>

  <div class="card">
    <div class="card-label"><span class="dot"></span>Shift Value</div>
    <div class="shift-row">
      <div class="shift-num" id="shiftNum">3</div>
      <input type="range" id="shiftSlider" min="1" max="25" value="3">
    </div>
    <div class="shift-ticks">
      <span>1</span><span>5</span><span>10</span><span>15</span><span>20</span><span>25</span>
    </div>
  </div>

  <div class="btn-row">
    <button class="btn btn-encrypt" id="btnEncrypt" onclick="doAction('encrypt')">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
      <span class="spinner" id="spinEncrypt"></span>
      Encrypt
    </button>
    <button class="btn btn-decrypt" id="btnDecrypt" onclick="doAction('decrypt')">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 9.9-1"/></svg>
      <span class="spinner" id="spinDecrypt"></span>
      Decrypt
    </button>
    <button class="btn btn-brute" id="btnBrute" onclick="doAction('brute')">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/></svg>
      <span class="spinner" id="spinBrute"></span>
      Brute Force
    </button>
  </div>

  <div class="card">
    <div class="output-header">
      <div class="card-label" style="margin:0">
        <span class="dot" id="outDot"></span>
        Output
      </div>
      <div style="display:flex;gap:8px;align-items:center">
        <span class="output-badge" id="outBadge">—</span>
        <button class="copy-btn" id="useInputBtn" onclick="useAsInput()" style="display:none;">→ Use as Input</button>
        <button class="copy-btn" id="copyBtn" onclick="copyOutput()">Copy</button>
      </div>
    </div>
    <textarea id="outputBox" class="output-box" readonly placeholder="Output will appear here..." rows="4" spellcheck="false"></textarea>
  </div>

  <div class="card">
    <div class="card-label">
      <span class="dot"></span>
      Cipher Alphabet Map
      <span id="mapBadge" style="font-size:10px;color:var(--green-dim);font-weight:400;letter-spacing:0;text-transform:none;">— encrypt mode</span>
    </div>
    <div class="map-scroll"><div class="cipher-map" id="cipherMap"></div></div>
  </div>

  <div class="card brute-panel" id="brutePanel">
    <div class="card-label">
      <span class="dot" style="background:var(--blue);box-shadow:0 0 6px var(--blue)"></span>
      Brute Force Analysis — All 25 Shifts
    </div>
    <div class="brute-list" id="bruteList"></div>
  </div>

  <footer>
    <span>Caesar Cipher · Internship Project</span>
    <span>SkillCraft Technology &copy; 2024</span>
  </footer>
</div>

<div class="toast" id="toast"></div>

<script>
  const slider   = document.getElementById('shiftSlider');
  const shiftNum = document.getElementById('shiftNum');
  let   currentMode = 'encrypt';

  slider.addEventListener('input', () => {
    shiftNum.textContent = slider.value;
    buildCipherMap(parseInt(slider.value), currentMode);
  });

  // ── API call to Python server ─────────────────────────────────────────────

  async function callAPI(action, text, shift) {
    const res = await fetch('/api', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ action, text, shift })
    });
    if (!res.ok) throw new Error(`Server error: ${res.status}`);
    return res.json();
  }

  // ── Actions ───────────────────────────────────────────────────────────────

  async function doAction(action) {
    const msg = document.getElementById('inputBox').value;
    if (!msg.trim()) { showToast('⚠ Please enter a message.', true); return; }
    const shift = parseInt(slider.value);
    const spinId = { encrypt: 'spinEncrypt', decrypt: 'spinDecrypt', brute: 'spinBrute' }[action];
    document.getElementById(spinId).classList.add('active');
    try {
      const data = await callAPI(action, msg, shift);
      if (action === 'encrypt') {
        currentMode = 'encrypt';
        setOutput(data.result, `ENCRYPTED · shift ${shift}`, false);
        buildCipherMap(shift, 'encrypt');
        hideBrute();
        setHint(`↑ To decrypt this, click <strong style="color:var(--green)">→ Use as Input</strong> below, then click <strong style="color:var(--red)">Decrypt</strong>`);
        showUseAsInput(true);
      } else if (action === 'decrypt') {
        currentMode = 'decrypt';
        setOutput(data.result, `DECRYPTED · shift ${shift}`, true);
        buildCipherMap(shift, 'decrypt');
        hideBrute();
        setHint(`↑ Decrypted result. To encrypt again, type a new message above.`);
        showUseAsInput(false);
      } else {
        renderBrute(data.results);
      }
    } catch (e) {
      showToast('✗ ' + e.message, true);
    } finally {
      document.getElementById(spinId).classList.remove('active');
    }
  }

  // ── Output ────────────────────────────────────────────────────────────────

  function setOutput(text, badgeText, isDecrypt) {
    const box   = document.getElementById('outputBox');
    const badge = document.getElementById('outBadge');
    const dot   = document.getElementById('outDot');
    box.value     = text;
    box.className = 'output-box flash' + (isDecrypt ? ' decrypt-mode' : '');
    setTimeout(() => box.classList.remove('flash'), 300);
    badge.textContent = badgeText;
    badge.className   = 'output-badge' + (isDecrypt ? ' decrypt-mode' : '');
    dot.style.background = isDecrypt ? 'var(--red)' : 'var(--green)';
    dot.style.boxShadow  = isDecrypt ? '0 0 6px var(--red)' : '0 0 6px var(--green)';
    shiftNum.className   = 'shift-num' + (isDecrypt ? ' decrypt-mode' : '');
  }

  // ── Cipher Map ────────────────────────────────────────────────────────────

  function buildCipherMap(shift, mode) {
    const map   = document.getElementById('cipherMap');
    const badge = document.getElementById('mapBadge');
    badge.textContent = `— ${mode} mode`;
    badge.style.color = mode === 'encrypt' ? 'var(--green-dim)' : 'var(--red-dim)';
    const effShift = mode === 'encrypt' ? shift : (26 - shift) % 26;
    map.innerHTML = '';
    for (let i = 0; i < 26; i++) {
      const plain  = String.fromCharCode(65 + i);
      const cipher = String.fromCharCode((i + effShift) % 26 + 65);
      const cell   = document.createElement('div');
      cell.className = 'map-cell';
      cell.innerHTML = `<span class="map-plain">${plain}</span><span class="map-arrow">↓</span><span class="map-cipher${mode==='decrypt'?' decrypt-mode':''}">${cipher}</span>`;
      map.appendChild(cell);
    }
  }

  // ── Brute Force ───────────────────────────────────────────────────────────

  function renderBrute(results) {
    hideBrute();
    const list = document.getElementById('bruteList');
    list.innerHTML = '';
    results.forEach(([s, text]) => {
      const item = document.createElement('div');
      item.className = 'brute-item';
      item.innerHTML = `
        <span class="brute-shift">shift ${String(s).padStart(2,' ')}</span>
        <span class="brute-text">${escHtml(text)}</span>
        <button class="brute-copy" onclick="bruteUse(${s},this)">Use</button>`;
      list.appendChild(item);
    });
    document.getElementById('brutePanel').classList.add('active');
  }

  function bruteUse(shift, btn) {
    slider.value = shift;
    shiftNum.textContent = shift;
    const text = btn.previousElementSibling.textContent;
    setOutput(text, `DECRYPTED · shift ${shift}`, true);
    buildCipherMap(shift, 'decrypt');
    showToast(`✓ Shift ${shift} applied`);
  }

  function hideBrute() {
    document.getElementById('brutePanel').classList.remove('active');
  }

  // ── Use as Input ──────────────────────────────────────────────────────────

  function useAsInput() {
    const text = document.getElementById('outputBox').value;
    if (!text) return;
    document.getElementById('inputBox').value = text;
    showUseAsInput(false);
    setHint(`↑ Encrypted text loaded — now click <strong style="color:var(--red)">Decrypt</strong> with the same shift`);
    document.getElementById('inputBox').focus();
    showToast('✓ Encrypted text moved to input');
  }

  function setHint(html) {
    document.getElementById('inputHint').innerHTML = html;
  }

  function showUseAsInput(show) {
    const btn = document.getElementById('useInputBtn');
    btn.style.display = show ? 'inline-block' : 'none';
    if (show) {
      btn.style.color        = 'var(--green)';
      btn.style.borderColor  = 'var(--green)';
    }
  }

  // ── Copy ──────────────────────────────────────────────────────────────────

  function copyOutput() {
    const text = document.getElementById('outputBox').value;
    if (!text) return;
    navigator.clipboard.writeText(text).then(() => {
      const btn = document.getElementById('copyBtn');
      btn.textContent = 'Copied!';
      btn.classList.add('copied');
      setTimeout(() => { btn.textContent = 'Copy'; btn.classList.remove('copied'); }, 1500);
    });
  }

  // ── Toast ─────────────────────────────────────────────────────────────────

  let toastTimer;
  function showToast(msg, isError = false) {
    const t = document.getElementById('toast');
    t.textContent = msg;
    t.className = 'toast show' + (isError ? ' error' : '');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => t.className = 'toast', 2400);
  }

  function escHtml(str) {
    return str.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  }

  buildCipherMap(3, 'encrypt');
</script>
</body>
</html>"""


# ── Request handler ───────────────────────────────────────────────────────────

class Handler(BaseHTTPRequestHandler):

    def log_message(self, fmt, *args):  # custom clean log
        print(f"  [{self.address_string()}] {fmt % args}")

    # ── GET / → serve HTML ────────────────────────────────────────────────────

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path in ("/", "/index.html"):
            body = HTML.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self._not_found()

    # ── POST /api → cipher operations ─────────────────────────────────────────

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/api":
            self._not_found()
            return

        length = int(self.headers.get("Content-Length", 0))
        raw    = self.rfile.read(length)

        try:
            payload = json.loads(raw)
            action  = payload.get("action", "")
            text    = payload.get("text", "")
            shift   = int(payload.get("shift", 3))

            if action == "encrypt":
                response = {"result": encrypt(text, shift)}
            elif action == "decrypt":
                response = {"result": decrypt(text, shift)}
            elif action == "brute":
                response = {"results": brute_force(text)}
            else:
                self._bad_request(f"Unknown action: {action!r}")
                return

            self._json_response(200, response)

        except (json.JSONDecodeError, ValueError) as exc:
            self._bad_request(str(exc))

    # ── helpers ───────────────────────────────────────────────────────────────

    def _json_response(self, code: int, data: dict):
        body = json.dumps(data).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _bad_request(self, msg: str):
        self._json_response(400, {"error": msg})

    def _not_found(self):
        self._json_response(404, {"error": "Not found"})


# ── Entry point ───────────────────────────────────────────────────────────────

def main():
    server = HTTPServer((HOST, PORT), Handler)
    url    = f"http://{HOST}:{PORT}"
    print("=" * 52)
    print("  Caesar Cipher  —  SkillCraft Technology")
    print("=" * 52)
    print(f"  Server running at  {url}")
    print(f"  Opening browser automatically...")
    print(f"  Press Ctrl+C to stop.\n")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server stopped.")
        server.server_close()


if __name__ == "__main__":
    main()

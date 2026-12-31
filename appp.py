import html

import streamlit as st

# ---------- EDIT THESE ----------
THEIR_NAME = "My Love"
YOUR_NAME = "Yours, always"
MESSAGE = [
    "The best part of this year was meeting you and becoming who we are today. "
    "It's not just the best part of this year, but one of the best things that "
    "has ever happened in my life. This bond will last for a lifetime.",
    "This is just a simple letter-card website that I made for you. I thought of "
    "doing something different, something special just for you. Hope you like it.",
    "Love you... I love you soooo much! ❤️",
]
# --------------------------------

st.set_page_config(page_title="Happy New Year 2027 ❤️", page_icon="🎆", layout="wide")

# Hide Streamlit's own header and padding so the card fills the screen
st.markdown(
    """
    <style>
    header, footer, #MainMenu {visibility: hidden;}
    .stApp {background: #070617;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    [data-testid="stVerticalBlock"] {gap: 0;}
    iframe {width: 100% !important; height: 100vh !important;
            height: 100dvh !important; border: none; display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

PAGE = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Lora:ital@0;1&display=swap" rel="stylesheet">
<style>
  * {box-sizing: border-box; margin: 0; padding: 0;}
  html, body {height: 100%; overflow: hidden; background: #070617;
              font-family: 'Lora', Georgia, serif;}
  canvas {position: fixed; inset: 0; width: 100%; height: 100%;}
  .wrap {position: relative; height: 100%; display: flex; flex-direction: column;
         align-items: center; justify-content: center; padding: 18px; text-align: center;}
  h1 {font-family: 'Great Vibes', cursive; font-weight: 400; color: #ffe3a3;
      font-size: clamp(38px, 9vw, 70px); text-shadow: 0 0 22px #ff5c8a;}
  #count {color: #ffd0dc; margin: 8px 0 26px; font-size: 15px;}
  button {font: inherit; font-size: 18px; color: #fff; cursor: pointer; border: none;
          padding: 15px 32px; border-radius: 40px;
          background: linear-gradient(135deg, #ff4d7d, #c9184a);
          box-shadow: 0 0 28px #ff4d7d99; animation: beat 1.4s infinite;}
  @keyframes beat {50% {transform: scale(1.07);}}
  .card {display: none; width: 100%; max-width: 560px; max-height: 68%; overflow-y: auto;
         background: rgba(255, 248, 240, .95); color: #4a1c2c; text-align: left;
         border-radius: 18px; padding: 28px 24px; line-height: 1.75; font-size: 16px;
         box-shadow: 0 0 45px #ff5c8a77; animation: rise 1s ease both;}
  @keyframes rise {from {opacity: 0; transform: translateY(40px) scale(.95);}}
  .card h2 {font-family: 'Great Vibes', cursive; font-weight: 400; font-size: 36px;
            color: #c9184a; margin-bottom: 8px;}
  .card p {margin-bottom: 14px; opacity: 0; animation: fade 1.5s ease forwards;}
  @keyframes fade {to {opacity: 1;}}
  .sign {text-align: right; font-style: italic; color: #c9184a;}
</style>
</head>
<body>
<canvas id="sky"></canvas>
<div class="wrap">
  <h1>Happy New Year 2027</h1>
  <div id="count"></div>
  <button id="open">💌 Open your letter</button>
  <div class="card" id="card">
    <h2>Dear __THEIR_NAME__,</h2>
    __MESSAGE__
    <div class="sign">__YOUR_NAME__</div>
  </div>
</div>

<script>
const canvas = document.getElementById('sky');
const ctx = canvas.getContext('2d');
let W, H, rockets = [], sparks = [];

function resize() {
  W = canvas.width = window.innerWidth;
  H = canvas.height = window.innerHeight;
}
window.addEventListener('resize', resize);
resize();

const rand = (a, b) => a + Math.random() * (b - a);

function launch(x, targetY) {
  rockets.push({x: x ?? rand(W * .1, W * .9), y: H,
                target: targetY ?? rand(H * .1, H * .5), hue: rand(0, 360)});
}

function explode(r) {
  const heart = Math.random() < .35;          // some bursts are heart shaped
  const size = Math.min(W, H) / 700 + .4;
  for (let i = 0; i < 90; i++) {
    let vx, vy;
    if (heart) {
      const t = i / 90 * Math.PI * 2;
      vx = 16 * Math.sin(t) ** 3 * .25 * size;
      vy = -(13 * Math.cos(t) - 5 * Math.cos(2 * t)
             - 2 * Math.cos(3 * t) - Math.cos(4 * t)) * .25 * size;
    } else {
      const a = rand(0, Math.PI * 2), s = rand(1, 6) * size;
      vx = Math.cos(a) * s;
      vy = Math.sin(a) * s;
    }
    sparks.push({x: r.x, y: r.y, vx, vy, life: 1, hue: heart ? 345 : r.hue});
  }
}

function draw() {
  // fade the old frame to leave glowing trails
  ctx.fillStyle = 'rgba(7, 6, 23, .22)';
  ctx.fillRect(0, 0, W, H);

  rockets = rockets.filter(r => {
    r.y -= Math.max(4, (r.y - r.target) * .04);
    ctx.fillStyle = `hsl(${r.hue}, 100%, 80%)`;
    ctx.fillRect(r.x - 1.5, r.y, 3, 10);
    if (r.y <= r.target) { explode(r); return false; }
    return true;
  });

  sparks = sparks.filter(p => {
    p.x += p.vx; p.y += p.vy;
    p.vx *= .97; p.vy = p.vy * .97 + .04;
    p.life -= .013;
    ctx.fillStyle = `hsla(${p.hue}, 100%, 65%, ${Math.max(p.life, 0)})`;
    ctx.beginPath();
    ctx.arc(p.x, p.y, 2.2, 0, Math.PI * 2);
    ctx.fill();
    return p.life > 0;
  });

  requestAnimationFrame(draw);
}
draw();
setInterval(() => launch(), 800);

// tap anywhere on the sky to launch a firework there
document.querySelector('.wrap').addEventListener('click', e => {
  if (!e.target.closest('.card, button')) launch(e.clientX, e.clientY);
});

document.getElementById('open').onclick = e => {
  e.target.style.display = 'none';
  const card = document.getElementById('card');
  card.style.display = 'block';
  card.querySelectorAll('p').forEach((p, i) => p.style.animationDelay = (.8 + i * 2) + 's');
  for (let i = 0; i < 6; i++) setTimeout(launch, i * 200);
};

// countdown to midnight on the viewer's own clock
const newYear = new Date(2027, 0, 1);
function tick() {
  const s = Math.floor((newYear - new Date()) / 1000);
  document.getElementById('count').textContent = s > 0
    ? `${Math.floor(s / 3600)}h ${Math.floor(s / 60) % 60}m ${s % 60}s until our new year`
    : '✨ Our new year is here ✨';
}
tick();
setInterval(tick, 1000);
</script>
</body>
</html>
"""

paragraphs = "".join(f"<p>{html.escape(line)}</p>" for line in MESSAGE)
page = (
    PAGE.replace("__THEIR_NAME__", html.escape(THEIR_NAME))
    .replace("__YOUR_NAME__", html.escape(YOUR_NAME))
    .replace("__MESSAGE__", paragraphs)
)

if hasattr(st, "iframe"):  # newer Streamlit versions
    st.iframe(page, height=750)
else:  # older versions
    import streamlit.components.v1 as components

    components.html(page, height=750)

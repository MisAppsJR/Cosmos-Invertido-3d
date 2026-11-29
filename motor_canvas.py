def obtener_html_simulador():
    return """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; color: #e5e7eb; -webkit-tap-highlight-color: transparent; }
  html, body { width: 100%; height: 100%; background-color: #030305; overflow: hidden; }
  body { display: flex; flex-direction: column; padding: 6px 10px; gap: 6px; }
  .top-bar { display: flex; justify-content: space-between; align-items: center; background: #0c0e13; padding: 6px 12px; border-radius: 8px; border: 1px solid #262933; flex-shrink: 0; gap: 6px; }
  .title { font-size: 15px; font-weight: 700; color: #f97316; white-space: nowrap; letter-spacing: 0.3px; }
  .clock-box { display: flex; align-items: center; gap: 5px; background: #040507; padding: 4px 10px; border-radius: 6px; border: 1px solid #2e323d; }
  .clock { font-family: 'Consolas', monospace; font-size: 18px; font-weight: bold; color: #facc15; letter-spacing: 1px; margin-right: 2px; }
  select { background: #181b22; color: #f3f4f6; border: 1px solid #3f4452; padding: 3px 6px; border-radius: 6px; font-size: 12px; cursor: pointer; outline: none; }
  .controls { display: flex; align-items: center; gap: 5px; }
  button { background: #181b22; border: 1px solid #3f4452; color: #f3f4f6; padding: 5px 9px; border-radius: 6px; cursor: pointer; font-size: 12px; font-weight: 500; white-space: nowrap; transition: 0.15s; }
  button:hover { background: #ea580c; border-color: #fb923c; color: #ffffff; font-weight: 600; }
  .mini-btn { padding: 2px 7px; font-size: 12px; font-weight: bold; }
  .main-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; flex: 1; min-height: 0; width: 100%; }
  .panel { position: relative; background: #010102; border: 1px solid #262933; border-radius: 10px; overflow: hidden; width: 100%; height: 100%; min-height: 0; }
  .panel-header { position: absolute; top: 8px; left: 10px; right: 10px; display: flex; justify-content: space-between; align-items: center; pointer-events: none; z-index: 10; gap: 4px; }
  .panel-title { font-size: 12px; background: rgba(10, 11, 15, 0.88); padding: 4px 9px; border-radius: 6px; border: 1px solid #2e323d; display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
  .zoom-btns { pointer-events: auto; display: flex; gap: 4px; flex-shrink: 0; }
  .zoom-btns button { padding: 3px 8px; font-size: 13px; font-weight: bold; background: rgba(15, 17, 23, 0.92); }
  .legend-bar { position: absolute; bottom: 6px; left: 8px; right: 8px; background: rgba(10, 11, 15, 0.86); border: 1px solid #2e323d; border-radius: 6px; padding: 3px 9px; font-size: 11px; display: flex; flex-wrap: wrap; gap: 9px; pointer-events: none; width: fit-content; max-width: calc(100% - 16px); }
  canvas { width: 100%; height: 100%; display: block; cursor: grab; touch-action: none; }
  canvas:active { cursor: grabbing; }
  #canvasMacro { cursor: pointer; }

  @media (max-width: 980px), (max-height: 540px) {
    body { padding: 4px 6px; gap: 4px; }
    .top-bar { padding: 3px 6px; gap: 4px; flex-wrap: wrap; justify-content: center; }
    .title { font-size: 12px; }
    .clock-box { padding: 2px 6px; gap: 4px; }
    .clock { font-size: 13px; }
    select { font-size: 11px; padding: 2px 4px; }
    button { padding: 3px 6px; font-size: 11px; }
    .mini-btn { padding: 1px 5px; font-size: 11px; }
    #vol-slider, .hide-mobile { display: none !important; }
    .main-grid { gap: 6px; }
    .panel-header { top: 4px; left: 6px; right: 6px; }
    .panel-title { font-size: 10px; padding: 2px 6px; }
    .zoom-btns button { padding: 2px 6px; font-size: 11px; }
    .legend-bar { font-size: 9px; padding: 2px 6px; gap: 5px; bottom: 4px; left: 4px; }
  }

  @media (max-width: 720px) and (orientation: portrait) {
    .main-grid { grid-template-columns: 1fr; grid-template-rows: 1fr 1fr; }
  }
</style>
</head>
<body>
<div class="top-bar">
  <div class="title">🕳️ El Cosmos Invertido 3D</div>
  <div class="clock-box">
    <span class="clock" id="reloj">00:00:00</span>
    <select id="sel-ciclo" onchange="cambiarCiclo()" title="Fase del Ciclo">
      <option value="1" selected>📈 Expansión (Siembra → Saturación)</option>
      <option value="-1">📉 Implosión (Fusión → Punto Cero)</option>
    </select>
    <select id="sel-paleta" onchange="cambiarPaleta()" title="Filtro de Espectro">
      <option value="hibrido" selected>🌗 Híbrido (Gris + Fuego)</option>
      <option value="illustris">🔥 Térmico Illustris</option>
      <option value="negativo">📓 Negativo B/N</option>
    </select>
    <button class="mini-btn" onclick="ajustarEscala(-0.3)" title="Reducir Velocidad Global">-</button>
    <select id="sel-ritmo" onchange="cambiarModoSelect()" title="Velocidad del Ciclo">
      <option value="0.3">🐢 Lenta</option>
      <option value="1.0" selected>⏩ Normal</option>
      <option value="2.5">🚀 Rápida</option>
    </select>
    <span id="lbl-esc" style="font-size:11px;color:#9ca3af;min-width:28px;text-align:center;">x1.0</span>
    <button class="mini-btn" onclick="ajustarEscala(0.3)" title="Aumentar Velocidad Global">+</button>
  </div>
  <div class="controls">
    <button id="btn-audio" onclick="toggleAudio()">🔊 ON</button>
    <input type="range" id="vol-slider" min="0" max="1" step="0.05" value="0.75" oninput="cambiarVolumen()" style="width:54px;accent-color:#f97316;cursor:pointer;" title="Volumen">
    <button onclick="setPlay(true)">▶️ Iniciar</button>
    <button onclick="setPlay(false)">⏸️ Pausa</button>
    <button onclick="stepForward()">⏭️ +1</button>
    <button onclick="resetSim()">🔄 Reiniciar</button>
  </div>
</div>

<div class="main-grid">
  <div class="panel">
    <div class="panel-header">
      <div class="panel-title">
        🌐 Globo (Nivel 9) | Radio: <span id="lbl-radio" style="color:#fb923c;font-weight:bold;">1.00x</span>
        <span id="lbl-fase" style="color:#facc15;font-weight:bold;"></span>
        <span class="hide-mobile" style="color:#9ca3af;font-size:11px;">(🖱️ Clic: Pausa | Rueda: Tamaño)</span>
      </div>
      <div class="zoom-btns">
        <button onclick="zoomMacro = Math.min(2.2, zoomMacro * 1.15)">🔍+</button>
        <button onclick="zoomMacro = Math.max(0.45, zoomMacro / 1.15)">🔍-</button>
      </div>
    </div>
    <canvas id="canvasMacro"></canvas>
    <div class="legend-bar">
      <span>⚫ Bolsas AN (Confinadas)</span>
      <span>🌫️ Nubes Translúcidas (~27%)</span>
      <span>🔥 Masa Galáctica en Acreción (~5%)</span>
    </div>
  </div>

  <div class="panel">
    <div class="panel-header">
      <div class="panel-title">
        🔮 Esfera 3D Interior (Nivel 7-8) | <span id="estado-tiempo" style="color:#34d399;font-weight:bold;">▶️ Flujo Relajado</span>
        <span id="lbl-zoom-det" style="color:#9ca3af;font-size:11px;">x1.0</span>
        <span class="hide-mobile" style="color:#9ca3af;font-size:11px;">(🖱️ Arrastra: Girar 3D)</span>
      </div>
      <div class="zoom-btns">
        <button onclick="zoomDetalle = Math.min(8.0, zoomDetalle * 1.25)">🔍+</button>
        <button onclick="zoomDetalle = Math.max(0.45, zoomDetalle / 1.25)">🔍-</button>
        <button onclick="resetCamara3D()" title="Centrar Vista 3D">🎯 3D</button>
      </div>
    </div>
    <canvas id="canvasZoom"></canvas>
  </div>
</div>

<script>
const cMacro = document.getElementById('canvasMacro'), ctxM = cMacro.getContext('2d');
const cZoom = document.getElementById('canvasZoom'), ctxZ = cZoom.getContext('2d');

let playing = false, simTime = 0, radioActual = 1.0, direccion = 1, lastTs = 0;
let zoomMacro = 1.0, zoomDetalle = 1.0, escala = 1.0;
let paleta = 'hibrido';

// Cámara 3D exclusiva del panel derecho (Esfera Interior)
let camZoom = { yaw: 0.35, pitch: 0.22 };
let dragState = { active: false, moved: false, lastX: 0, lastY: 0 };

let seed = 88421;
function rnd() {
  seed = (seed * 16807) % 2147483647;
  return (seed - 1) / 2147483646;
}

// 1. RED VOLUMÉTRICA 3D CON DISPERSIÓN DESDE EL CENTRO HACIA LA PERIFERIA (300 NODOS)
const TOTAL_NODOS = 300;
const bolsas = [];
const goldenAngle = Math.PI * (3 - Math.sqrt(5));

for (let i = 0; i < TOTAL_NODOS; i++) {
  let yNorm = 1 - (i / (TOTAL_NODOS - 1)) * 2;
  let rSlice = Math.sqrt(Math.max(0, 1 - yNorm * yNorm));
  let theta = goldenAngle * i + (rnd() - 0.5) * 0.42;

  // Sesgo radial hacia el exterior para rellenar la periferia sin sobrecargar el centro
  let radioEsfera = 0.24 + Math.pow(rnd(), 0.32) * 0.64;

  let bx = rSlice * Math.cos(theta) * radioEsfera + (rnd() - 0.5) * 0.05;
  let by = yNorm * radioEsfera + (rnd() - 0.5) * 0.05;
  let bz = rSlice * Math.sin(theta) * radioEsfera + (rnd() - 0.5) * 0.05;

  let mod = Math.hypot(bx, by, bz);
  if (mod < 0.22 && mod > 0.001) {
    let emp = 0.22 + rnd() * 0.14;
    bx *= (emp / mod); by *= (emp / mod); bz *= (emp / mod);
  }
  mod = Math.hypot(bx, by, bz);
  if (mod > 0.88) {
    bx *= (0.88 / mod); by *= (0.88 / mod); bz *= (0.88 / mod);
  }

  let esSupermasivo = (i % 13 === 0);
  let esMediano = !esSupermasivo && (i % 3 === 0);
  let masaBase = esSupermasivo ? (2.15 + rnd() * 0.65) : (esMediano ? (1.15 + rnd() * 0.45) : (0.58 + rnd() * 0.35));

  let umbralNacimiento = esSupermasivo ? (0.04 + rnd() * 0.14) : (esMediano ? (0.14 + rnd() * 0.26) : (0.24 + rnd() * 0.48));
  let umbralAbsorcion = esSupermasivo ? 1.05 : (esMediano ? (0.64 + rnd() * 0.28) : (0.42 + rnd() * 0.36));

  let sentidoGiro = (rnd() > 0.35) ? 1 : -1;

  // Estrellas y masa galáctica luminosa orbitando en espiral alrededor de cada bolsa
  let numEstrellas = esSupermasivo ? 54 : (esMediano ? 32 : 18);
  let brazos = esSupermasivo ? 3 : 2;
  let espuma = Array.from({length: numEstrellas}, (_, p) => {
    let frac = (p + rnd()) / numEstrellas;
    let rOrb = 0.22 + Math.pow(frac, 0.72) * 0.90;
    let brazo = p % brazos;
    let angOrb = (brazo / brazos) * Math.PI * 2 + frac * 3.4 + (rnd() - 0.5) * 0.45;
    let temp = 1.0 - frac * 0.85;
    return {
      rOrb, angOrb,
      vel: (0.72 + rnd() * 0.55) / Math.sqrt(rOrb),
      sz: esSupermasivo ? (0.95 + rnd() * 1.45) : (0.75 + rnd() * 1.15),
      temp,
      desfase: rnd() * 6.28
    };
  });

  // Lóbulos de las nubes de corriente translúcida envolviendo y arremolinándose
  let nubes = Array.from({length: 3}, (_, c) => ({
    escalaR: 0.90 + c * 0.28,
    velRot: (0.22 + rnd() * 0.26) * (c % 2 === 0 ? 1 : -0.8) * sentidoGiro,
    fase: rnd() * 6.28,
    alphaBase: (esSupermasivo ? 0.24 : 0.17) - c * 0.035,
    lobulos: Array.from({length: 9}, (_, k) => 0.78 + 0.34 * Math.sin(i * 2.1 + c * 1.9 + k * 1.4 + rnd()))
  }));

  bolsas.push({
    id: i, bx, by, bz, masaBase, esSupermasivo, esMediano,
    umbralNacimiento, umbralAbsorcion, sentidoGiro,
    fase: rnd() * Math.PI * 2,
    freqOrbita: 0.20 + rnd() * 0.32,
    radioOrbitaLocal: 0.015 + rnd() * 0.024,
    espuma, nubes
  });
}

// 2. RED DE PUENTES Y FILAMENTOS CURVOS ENVOLVENTES EN 3D
const filamentos = [];
for (let i = 0; i < bolsas.length; i++) {
  let vecinos = [];
  for (let j = 0; j < bolsas.length; j++) {
    if (i === j) continue;
    let d = Math.hypot(bolsas[i].bx - bolsas[j].bx, bolsas[i].by - bolsas[j].by, bolsas[i].bz - bolsas[j].bz);
    if (d < 0.36) vecinos.push({ j, d });
  }
  vecinos.sort((a, b) => a.d - b.d);
  let maxConn = bolsas[i].esSupermasivo ? 6 : 4;

  for (let k = 0; k < Math.min(maxConn, vecinos.length); k++) {
    let j = vecinos[k].j;
    if (i < j) {
      filamentos.push({
        i, j,
        curvatura: (rnd() - 0.5) * 0.16,
        grosorBase: (bolsas[i].esSupermasivo || bolsas[j].esSupermasivo) ? (1.4 + rnd() * 1.1) : (0.75 + rnd() * 0.7),
        faseOsc: rnd() * 6.28,
        freqOsc: 0.5 + rnd() * 0.8,
        esPrincipal: bolsas[i].esSupermasivo || bolsas[j].esSupermasivo,
        cuentas: Array.from({length: 6}, () => ({
          t: rnd(),
          vel: (0.06 + rnd() * 0.11) * (rnd() > 0.5 ? 1 : -1),
          calor: 0.3 + rnd() * 0.7
        }))
      });
    }
  }
}

// 3. RÍOS DE CORRIENTES OSCURAS ENVOLVENTES EN 3D
const riosOscuros = Array.from({length: 54}, (_, i) => {
  let yN = 1 - (i / 53) * 2;
  let rS = Math.sqrt(Math.max(0, 1 - yN * yN));
  let th = goldenAngle * i * 1.7;
  return {
    nx: rS * Math.cos(th),
    ny: yN,
    nz: rS * Math.sin(th),
    fase: rnd() * 6.28,
    espiral: (rnd() - 0.5) * 1.8,
    grosor: 1.1 + rnd() * 1.8
  };
});

// 4. ENJAMBRE DE PUNTITOS INCANDESCENTES PARA EL CÍRCULO DEL BIG BANG (PUNTO CERO)
const puntosBigBang = Array.from({length: 260}, (_, i) => {
  let ang = goldenAngle * i * 2.3 + rnd() * 0.4;
  let rad = Math.pow(rnd(), 0.58) * 0.96; // Llena uniformemente el círculo concentrado
  let zProf = (rnd() - 0.5) * 1.4;
  return {
    x: rad * Math.cos(ang),
    y: rad * Math.sin(ang),
    z: zProf,
    sz: 0.9 + rnd() * 1.8,
    temp: 0.45 + rnd() * 0.55,
    vel: 0.8 + rnd() * 1.6,
    fase: rnd() * 6.28
  };
});

function ajustarViewport() {
  const h = window.innerHeight || document.documentElement.clientHeight;
  if (h > 0 && document.body.style.height !== h + 'px') {
    document.documentElement.style.height = h + 'px';
    document.body.style.height = h + 'px';
  }
  if (cMacro.width !== cMacro.clientWidth || cMacro.height !== cMacro.clientHeight) {
    cMacro.width = cMacro.clientWidth;
    cMacro.height = cMacro.clientHeight;
  }
  if (cZoom.width !== cZoom.clientWidth || cZoom.height !== cZoom.clientHeight) {
    cZoom.width = cZoom.clientWidth;
    cZoom.height = cZoom.clientHeight;
  }
}
window.addEventListener('resize', ajustarViewport);
window.addEventListener('orientationchange', () => setTimeout(ajustarViewport, 150));
ajustarViewport();

function cambiarCiclo() { direccion = +document.getElementById('sel-ciclo').value; }
function cambiarPaleta() { paleta = document.getElementById('sel-paleta').value; }
function cambiarModoSelect() { escala = +document.getElementById('sel-ritmo').value; document.getElementById('lbl-esc').innerText = 'x' + escala.toFixed(1); }
function ajustarEscala(delta) { escala = Math.min(5.0, Math.max(0.1, +(escala + delta).toFixed(1))); document.getElementById('lbl-esc').innerText = 'x' + escala.toFixed(1); }
function resetCamara3D() { camZoom.yaw = 0.35; camZoom.pitch = 0.22; zoomDetalle = 1.0; }

// AUDIO SINTETIZADO DE GRAVEDAD Y REBOTE EN PUNTO CERO
let audioCtx = null, oscFondo = null, oscSub = null, oscArmonico = null, gainFondo = null, audioActivo = true, volumenMaster = 0.75;

function initAudio() {
  if (audioCtx) return;
  audioCtx = new (window.AudioContext || window.webkitAudioContext)();
  oscFondo = audioCtx.createOscillator();
  oscSub = audioCtx.createOscillator();
  oscArmonico = audioCtx.createOscillator();
  gainFondo = audioCtx.createGain();
  oscFondo.type = 'sawtooth';
  oscSub.type = 'sine';
  oscArmonico.type = 'triangle';
  const filtro = audioCtx.createBiquadFilter();
  filtro.type = 'lowpass';
  filtro.frequency.value = 175;
  oscFondo.frequency.value = 58;
  oscSub.frequency.value = 36;
  oscArmonico.frequency.value = 116;
  gainFondo.gain.value = 0.0001;
  oscFondo.connect(filtro);
  oscSub.connect(filtro);
  oscArmonico.connect(filtro);
  filtro.connect(gainFondo);
  gainFondo.connect(audioCtx.destination);
  oscFondo.start();
  oscSub.start();
  oscArmonico.start();
}

function cambiarVolumen() {
  volumenMaster = +document.getElementById('vol-slider').value;
  if (audioActivo && playing && gainFondo && audioCtx) {
    gainFondo.gain.setTargetAtTime(0.85 * volumenMaster, audioCtx.currentTime, 0.08);
  }
}

function toggleAudio() {
  audioActivo = !audioActivo;
  document.getElementById('btn-audio').innerText = audioActivo ? '🔊 ON' : '🔇 OFF';
  if (!audioActivo && gainFondo && audioCtx) {
    gainFondo.gain.setTargetAtTime(0.0001, audioCtx.currentTime, 0.08);
  } else if (audioActivo && playing && gainFondo && audioCtx) {
    gainFondo.gain.setTargetAtTime(0.85 * volumenMaster, audioCtx.currentTime, 0.2);
  }
}

function sonarRebotePuntoCero() {
  if (!audioActivo || volumenMaster <= 0) return;
  initAudio();
  if (audioCtx.state === 'suspended') audioCtx.resume();
  const now = audioCtx.currentTime;
  const osc = audioCtx.createOscillator();
  const gain = audioCtx.createGain();
  osc.type = 'sine';
  osc.frequency.setValueAtTime(105, now);
  osc.frequency.exponentialRampToValueAtTime(24, now + 2.4);
  gain.gain.setValueAtTime(1.4 * volumenMaster, now);
  gain.gain.exponentialRampToValueAtTime(0.001, now + 2.5);
  osc.connect(gain);
  gain.connect(audioCtx.destination);
  osc.start(now);
  osc.stop(now + 2.5);
}

function setPlay(v) {
  playing = v;
  if (v && audioActivo) {
    initAudio();
    if (audioCtx.state === 'suspended') audioCtx.resume();
    gainFondo.gain.setTargetAtTime(0.85 * volumenMaster, audioCtx.currentTime, 0.25);
  } else if (!v && gainFondo && audioCtx) {
    gainFondo.gain.setTargetAtTime(0.0001, audioCtx.currentTime, 0.1);
  }
}

function stepForward() {
  playing = false;
  simTime += 0.5 * escala;
  radioActual = Math.max(0.05, Math.min(2.50, radioActual + direccion * 0.017 * 0.5 * escala));
}

function resetSim() {
  setPlay(false);
  playing = false; simTime = 0; radioActual = 1.0; direccion = 1;
  document.getElementById('sel-ciclo').value = "1";
  zoomMacro = 1.0; zoomDetalle = 1.0;
  camZoom = { yaw: 0.35, pitch: 0.22 };
}

function formatClock(sec) {
  let s = Math.floor(sec * 45);
  let h = String(Math.floor(s / 3600)).padStart(2, '0');
  let m = String(Math.floor((s % 3600) / 60)).padStart(2, '0');
  let ss = String(s % 60).padStart(2, '0');
  return `${h}:${m}:${ss}`;
}

// INTERACCIÓN RATÓN / TÁCTIL
cMacro.addEventListener('click', () => setPlay(!playing));
cMacro.addEventListener('wheel', e => {
  e.preventDefault();
  zoomMacro = Math.min(2.2, Math.max(0.45, zoomMacro * (e.deltaY < 0 ? 1.1 : 0.9)));
}, { passive: false });

function onDownZoom(x, y) {
  dragState = { active: true, moved: false, lastX: x, lastY: y };
}
function onMoveZoom(x, y) {
  if (!dragState.active) return;
  let dx = x - dragState.lastX, dy = y - dragState.lastY;
  if (Math.hypot(dx, dy) > 3) dragState.moved = true;
  dragState.lastX = x; dragState.lastY = y;
  camZoom.yaw += dx * 0.0075;
  camZoom.pitch = Math.max(-1.45, Math.min(1.45, camZoom.pitch + dy * 0.0075));
}
function onUpZoom() {
  if (!dragState.active) return;
  if (!dragState.moved) setPlay(!playing);
  dragState.active = false;
}

cZoom.addEventListener('mousedown', e => onDownZoom(e.clientX, e.clientY));
window.addEventListener('mousemove', e => onMoveZoom(e.clientX, e.clientY));
window.addEventListener('mouseup', onUpZoom);
cZoom.addEventListener('wheel', e => {
  e.preventDefault();
  zoomDetalle = Math.min(8.0, Math.max(0.45, zoomDetalle * (e.deltaY < 0 ? 1.12 : 0.89)));
}, { passive: false });

cZoom.addEventListener('touchstart', e => { if (e.touches.length === 1) onDownZoom(e.touches[0].clientX, e.touches[0].clientY); }, { passive: true });
cZoom.addEventListener('touchmove', e => { if (dragState.active && e.touches.length === 1) { e.preventDefault(); onMoveZoom(e.touches[0].clientX, e.touches[0].clientY); } }, { passive: false });
window.addEventListener('touchend', onUpZoom);

// PROYECCIÓN 3D CON ROTACIÓN DE CÁMARA Y PERSPECTIVA
function proyectar3D(x, y, z, yaw, pitch, fovDist) {
  let cy = Math.cos(yaw), sy = Math.sin(yaw);
  let x1 = x * cy - z * sy;
  let z1 = x * sy + z * cy;
  let cp = Math.cos(pitch), sp = Math.sin(pitch);
  let y2 = y * cp - z1 * sp;
  let z2 = y * sp + z1 * cp;
  let persp = fovDist / Math.max(0.35, fovDist + z2);
  return { x: x1 * persp, y: y2 * persp, z: z2, persp };
}

function colorParticulaFuego(temp, golpeAriete, alpha) {
  if (paleta === 'negativo') {
    let v = Math.floor(195 + temp * 60);
    return `rgba(${v}, ${v}, ${v}, ${alpha})`;
  }
  if (paleta === 'illustris') {
    if (temp > 0.72) return `rgba(255, 248, 210, ${alpha})`;
    if (temp > 0.40) return `rgba(255, 130, 15, ${alpha})`;
    return `rgba(220, 30, 10, ${alpha})`;
  }
  if (golpeAriete > 0.45 && temp > 0.62) return `rgba(255, 252, 225, ${alpha})`;
  if (temp > 0.66) return `rgba(253, 224, 71, ${alpha})`;
  if (temp > 0.34) return `rgba(249, 115, 22, ${alpha})`;
  return `rgba(225, 38, 38, ${alpha})`;
}

function colorNubeTranslucida(alpha) {
  if (paleta === 'illustris') return `rgba(215, 65, 25, ${alpha})`;
  if (paleta === 'negativo') return `rgba(225, 232, 242, ${alpha * 1.25})`;
  return `rgba(182, 192, 208, ${alpha})`;
}

function dibujarNieblaEnvolvente(ctx, cx, cy, rBase, nube, anguloOrbita, t) {
  const pts = [];
  const n = nube.lobulos.length;
  for (let k = 0; k < n; k++) {
    let ang = (k / n) * Math.PI * 2 + anguloOrbita + nube.fase;
    let onda = 0.14 * Math.sin(t * 1.4 + k * 1.7 + nube.fase);
    let rad = rBase * nube.escalaR * (nube.lobulos[k] + onda);
    pts.push({ x: cx + rad * Math.cos(ang), y: cy + rad * Math.sin(ang) });
  }
  ctx.beginPath();
  for (let k = 0; k < n; k++) {
    let p1 = pts[k], p2 = pts[(k + 1) % n];
    let mx = (p1.x + p2.x) / 2, my = (p1.y + p2.y) / 2;
    if (k === 0) ctx.moveTo((pts[n - 1].x + p1.x) / 2, (pts[n - 1].y + p1.y) / 2);
    ctx.quadraticCurveTo(p1.x, p1.y, mx, my);
  }
  ctx.closePath();
}

function renderVista(ctx, w, h, isEsferaInterior) {
  ctx.clearRect(0, 0, w, h);
  ctx.save();
  ctx.translate(w / 2, h / 2);

  const R = radioActual;
  const progresoCiclo = Math.max(0, Math.min(1, (R - 0.05) / 2.45));

  // Factor de disolución y concentración en el Punto Cero (Big Bang) cuando R < 0.46
  const factorPuntoCero = R < 0.46 ? Math.min(1, (0.46 - R) / 0.41) : 0;
  const factorEngorde = 0.55 + Math.pow(progresoCiclo, 0.85) * 1.35;
  const boostGiroImplosion = direccion === -1 ? (1.0 + Math.pow(Math.max(0, (2.2 - R) / 2.0), 1.5) * 2.4) : 1.0;
  const golpeAriete = (direccion === -1 && R < 1.25 && R > 0.25) ? Math.sin(((1.25 - R) / 1.0) * Math.PI) : 0;

  const radioVisualEsfera = isEsferaInterior
    ? Math.min(w, h) * 0.45 * zoomDetalle
    : Math.min(w, h) * 0.47 * zoomMacro;

  const yaw = isEsferaInterior ? camZoom.yaw : 0.15;
  const pitch = isEsferaInterior ? camZoom.pitch : 0.10;
  const fovDist = isEsferaInterior ? 2.5 : 3.2;

  // Fondo esférico del Cosmos (Nivel 9) o de la Esfera Interior 3D
  let gradFondo = ctx.createRadialGradient(0, 0, radioVisualEsfera * 0.04, 0, 0, radioVisualEsfera);
  if (paleta === 'illustris') {
    gradFondo.addColorStop(0, factorPuntoCero > 0.35 ? 'rgba(255, 190, 60, 0.45)' : 'rgba(62, 12, 6, 0.42)');
    gradFondo.addColorStop(0.68, 'rgba(24, 5, 3, 0.30)');
    gradFondo.addColorStop(1, 'rgba(95, 22, 8, 0.05)');
  } else {
    gradFondo.addColorStop(0, factorPuntoCero > 0.35 ? 'rgba(251, 146, 60, 0.40)' : 'rgba(22, 26, 36, 0.55)');
    gradFondo.addColorStop(0.72, 'rgba(9, 11, 16, 0.38)');
    gradFondo.addColorStop(1, 'rgba(156, 163, 175, 0.06)');
  }
  ctx.beginPath();
  ctx.arc(0, 0, radioVisualEsfera, 0, Math.PI * 2);
  ctx.fillStyle = gradFondo;
  ctx.fill();
  ctx.lineWidth = isEsferaInterior ? 1.5 : 1.8;
  ctx.strokeStyle = paleta === 'illustris' ? 'rgba(239, 68, 68, 0.32)' : 'rgba(156, 163, 175, 0.28)';
  ctx.stroke();

  // Meridianos 3D sutiles en la Esfera Interior (panel derecho)
  if (isEsferaInterior) {
    ctx.save();
    ctx.beginPath();
    ctx.arc(0, 0, radioVisualEsfera, 0, Math.PI * 2);
    ctx.clip();
    for (let m = 0; m < 3; m++) {
      let angM = (m / 3) * Math.PI;
      ctx.beginPath();
      for (let s = 0; s <= 40; s++) {
        let a = (s / 40) * Math.PI * 2;
        let mx = Math.cos(a) * Math.cos(angM);
        let my = Math.sin(a);
        let mz = Math.cos(a) * Math.sin(angM);
        let p = proyectar3D(mx, my, mz, yaw, pitch, fovDist);
        let px = p.x * radioVisualEsfera;
        let py = p.y * radioVisualEsfera;
        if (s === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = 'rgba(156, 163, 175, 0.08)';
      ctx.lineWidth = 1.0;
      ctx.stroke();
    }
    ctx.restore();
  }

  // Recortar estrictamente al interior de la esfera para que NADA salga fuera del límite
  ctx.save();
  ctx.beginPath();
  ctx.arc(0, 0, radioVisualEsfera * 0.99, 0, Math.PI * 2);
  ctx.clip();

  // Factor de contracción radial hacia el círculo del Big Bang cuando R < 0.46
  const factorRadial = 0.24 + Math.pow(progresoCiclo, 0.34) * 0.72;

  // 1. CALCULAR ESTADO DINÁMICO 3D Y CICLO DE VIDA DE CADA BOLSA DE ENERGÍA
  const nodosProy = bolsas.map(b => {
    let estadoVida = 1.0;
    if (progresoCiclo < b.umbralNacimiento) {
      estadoVida = Math.max(0, 1.0 - (b.umbralNacimiento - progresoCiclo) / 0.08);
    } else if (!b.esSupermasivo && progresoCiclo > b.umbralAbsorcion) {
      estadoVida = Math.max(0, 1.0 - (progresoCiclo - b.umbralAbsorcion) / 0.10);
    }

    let angOrb = simTime * b.freqOrbita + b.fase;
    let dx = Math.cos(angOrb) * b.radioOrbitaLocal * (1 + golpeAriete * 1.4);
    let dy = Math.sin(angOrb * 1.15) * b.radioOrbitaLocal * (1 + golpeAriete * 1.4);
    let dz = Math.sin(angOrb * 0.85) * b.radioOrbitaLocal;

    let nx = (b.bx + dx) * factorRadial;
    let ny = (b.by + dy) * factorRadial;
    let nz = (b.bz + dz) * factorRadial;

    let mod = Math.hypot(nx, ny, nz);
    if (mod > 0.88) {
      nx *= (0.88 / mod); ny *= (0.88 / mod); nz *= (0.88 / mod);
    }

    let p = proyectar3D(nx, ny, nz, yaw, pitch, fovDist);
    let masaActual = b.masaBase * factorEngorde * (0.45 + 0.55 * estadoVida);

    return {
      b, sx: p.x * radioVisualEsfera, sy: p.y * radioVisualEsfera,
      z: p.z, persp: p.persp, estadoVida, masaActual, angOrb
    };
  });

  // 2. RÍOS DE CORRIENTES OSCURAS ENVOLVENTES EN 3D (MATERIA/ENERGÍA OSCURA)
  riosOscuros.forEach(ro => {
    ctx.beginPath();
    let pasos = isEsferaInterior ? 26 : 20;
    for (let s = 0; s <= pasos; s++) {
      let t = (s / pasos) * 2 - 1;
      let swirl = ro.fase + t * ro.espiral + Math.sin(simTime * 0.35 + t * 3 + ro.fase) * 0.25;
      let rC = Math.sqrt(Math.max(0.05, 1 - t * t)) * 0.86 * factorRadial;
      let rx = rC * Math.cos(swirl + ro.nx * 2.2);
      let ry = t * 0.86 * factorRadial;
      let rz = rC * Math.sin(swirl + ro.nz * 2.2);
      let p = proyectar3D(rx, ry, rz, yaw, pitch, fovDist);
      let px = p.x * radioVisualEsfera;
      let py = p.y * radioVisualEsfera;
      if (s === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.strokeStyle = colorNubeTranslucida((isEsferaInterior ? 0.14 : 0.11) * (1 - factorPuntoCero * 0.65));
    ctx.lineWidth = (isEsferaInterior ? 1.8 : 1.3) * ro.grosor;
    ctx.stroke();
  });

  // 3. FILAMENTOS Y PUENTES DE UNIÓN ENTRE BOLSAS DE ENERGÍA
  filamentos.forEach(f => {
    let n1 = nodosProy[f.i], n2 = nodosProy[f.j];
    let vis = Math.min(n1.estadoVida, n2.estadoVida) * (1 - factorPuntoCero * 0.75);
    if (vis <= 0.05) return;

    let distPantalla = Math.hypot(n2.sx - n1.sx, n2.sy - n1.sy);
    if (distPantalla > radioVisualEsfera * 0.65) return;

    let perspMedia = (n1.persp + n2.persp) * 0.5;
    let oscGrosor = 0.78 + 0.38 * Math.sin(simTime * f.freqOsc + f.faseOsc);
    let curv = f.curvatura * (1 + 0.25 * Math.sin(simTime * 0.7 + f.faseOsc));

    let mx = (n1.sx + n2.sx) * 0.5 - (n2.sy - n1.sy) * curv;
    let my = (n1.sy + n2.sy) * 0.5 + (n2.sx - n1.sx) * curv;

    // Envoltura translúcida del puente
    ctx.beginPath();
    ctx.moveTo(n1.sx, n1.sy);
    ctx.quadraticCurveTo(mx, my, n2.sx, n2.sy);
    ctx.strokeStyle = colorNubeTranslucida((f.esPrincipal ? 0.26 : 0.16) * vis);
    ctx.lineWidth = f.grosorBase * oscGrosor * perspMedia * (isEsferaInterior ? 2.1 : 1.45);
    ctx.stroke();

    // Núcleo energético cálido del puente
    ctx.beginPath();
    ctx.moveTo(n1.sx, n1.sy);
    ctx.quadraticCurveTo(mx, my, n2.sx, n2.sy);
    ctx.strokeStyle = paleta === 'negativo'
      ? `rgba(225, 225, 225, ${0.30 * vis})`
      : `rgba(249, 115, 22, ${(f.esPrincipal ? 0.36 : 0.22) * vis})`;
    ctx.lineWidth = f.grosorBase * oscGrosor * perspMedia * (isEsferaInterior ? 1.15 : 0.8);
    ctx.stroke();

    // Cuentas de materia viajando por el puente
    if (f.esPrincipal && vis > 0.35) {
      f.cuentas.forEach(c => {
        let t = (c.t + simTime * c.vel * boostGiroImplosion) % 1;
        if (t < 0) t += 1;
        let inv = 1 - t;
        let bx = inv * inv * n1.sx + 2 * inv * t * mx + t * t * n2.sx;
        let by = inv * inv * n1.sy + 2 * inv * t * my + t * t * n2.sy;
        ctx.beginPath();
        ctx.arc(bx, by, (isEsferaInterior ? 1.55 : 0.95) * perspMedia, 0, Math.PI * 2);
        ctx.fillStyle = colorParticulaFuego(c.calor, golpeAriete, 0.85 * vis);
        ctx.fill();
      });
    }
  });

  // 4. ORDENAR BOLSAS DE ATRÁS HACIA ADELANTE (Z-SORT 3D REAL)
  const ordenados = [...nodosProy].sort((a, b) => b.z - a.z);

  ordenados.forEach(item => {
    if (item.estadoVida <= 0.03) return;
    const b = item.b;
    const vis = item.estadoVida;

    let rHalo = (0.044 * item.masaActual) * radioVisualEsfera * item.persp;
    let rHorizonte = Math.max(isEsferaInterior ? 2.6 : 1.7, rHalo * 0.30) * (1 - factorPuntoCero);

    // 4A. NUBES DE CORRIENTE TRANSLÚCIDA ARREMOLINÁNDOSE ALREDEDOR DE LAS ESTRELLAS
    if (factorPuntoCero < 0.85) {
      b.nubes.forEach(nube => {
        let angNube = simTime * nube.velRot * boostGiroImplosion;
        dibujarNieblaEnvolvente(ctx, item.sx, item.sy, rHalo * 1.15, nube, angNube, simTime);
        let gradNube = ctx.createRadialGradient(item.sx, item.sy, rHorizonte * 0.9, item.sx, item.sy, rHalo * nube.escalaR * 1.25);
        let aNube = nube.alphaBase * vis * (1 - factorPuntoCero);
        gradNube.addColorStop(0, colorNubeTranslucida(aNube * 1.35));
        gradNube.addColorStop(0.58, colorNubeTranslucida(aNube * 0.75));
        gradNube.addColorStop(1, 'rgba(0, 0, 0, 0)');
        ctx.fillStyle = gradNube;
        ctx.fill();
      });
    }

    // 4B. RESPLANDOR DE DISCO SUAVE (AUREOLA REDUCIDA PARA RESALTAR NUBES Y ESTRELLAS)
    let rDisco = rHalo * (1.0 - factorPuntoCero * 0.35);
    let gradDisco = ctx.createRadialGradient(item.sx, item.sy, rHorizonte * 0.85, item.sx, item.sy, rDisco);
    if (paleta === 'negativo') {
      gradDisco.addColorStop(0, `rgba(255, 255, 255, ${0.42 * vis})`);
      gradDisco.addColorStop(0.5, `rgba(185, 195, 210, ${0.14 * vis})`);
      gradDisco.addColorStop(1, 'rgba(0, 0, 0, 0)');
    } else if (paleta === 'illustris') {
      gradDisco.addColorStop(0, `rgba(255, 195, 70, ${0.48 * vis})`);
      gradDisco.addColorStop(0.48, `rgba(220, 45, 12, ${0.18 * vis})`);
      gradDisco.addColorStop(1, 'rgba(120, 12, 4, 0)');
    } else {
      gradDisco.addColorStop(0, `rgba(253, 224, 71, ${0.42 * vis})`);
      gradDisco.addColorStop(0.45, `rgba(234, 88, 12, ${0.16 * vis})`);
      gradDisco.addColorStop(1, 'rgba(185, 28, 28, 0)');
    }
    ctx.beginPath();
    ctx.arc(item.sx, item.sy, rDisco, 0, Math.PI * 2);
    ctx.fillStyle = gradDisco;
    ctx.fill();

    // 4C. ESTRELLAS Y MASA GALÁCTICA ORBITANDO EN ESPIRAL DENTRO DE LA CORRIENTE
    let velAngular = simTime * 1.15 * b.sentidoGiro * boostGiroImplosion;
    b.espuma.forEach(p => {
      let cicloSuccion = (p.rOrb - ((simTime * 0.065 * boostGiroImplosion + p.desfase) % 0.80));
      if (cicloSuccion < 0.20) cicloSuccion += 0.80;

      let dist = cicloSuccion * rHalo * 1.18 * (1 - factorPuntoCero * 0.45);
      let ang = p.angOrb + velAngular * p.vel + (1.0 - cicloSuccion) * 2.5 * b.sentidoGiro;

      if (golpeAriete > 0.1) {
        dist += Math.sin(simTime * 8 + p.desfase) * rHalo * 0.24 * golpeAriete;
      }

      let px = item.sx + dist * Math.cos(ang);
      let py = item.sy + dist * Math.sin(ang);
      let calorActual = Math.min(1, p.temp + (1.0 - cicloSuccion) * 0.38 + factorPuntoCero * 0.35);

      ctx.beginPath();
      ctx.arc(px, py, (isEsferaInterior ? p.sz * 1.38 : p.sz * 0.88) * item.persp, 0, Math.PI * 2);
      ctx.fillStyle = colorParticulaFuego(calorActual, golpeAriete, 0.94 * vis);
      ctx.fill();
    });

    // 4D. HORIZONTE DE SUCESOS CON AUREOLA FINA (O DISOLUCIÓN EN PUNTITOS EN EL PUNTO CERO)
    if (rHorizonte > 0.65) {
      let rFoton = rHorizonte * 1.42;
      let gradFoton = ctx.createRadialGradient(item.sx, item.sy, rHorizonte * 0.85, item.sx, item.sy, rFoton);
      if (paleta === 'negativo') {
        gradFoton.addColorStop(0, `rgba(255, 255, 255, ${0.85 * vis})`);
        gradFoton.addColorStop(1, 'rgba(0, 0, 0, 0)');
      } else {
        gradFoton.addColorStop(0, `rgba(254, 240, 138, ${0.88 * vis})`);
        gradFoton.addColorStop(0.55, `rgba(249, 115, 22, ${0.42 * vis})`);
        gradFoton.addColorStop(1, 'rgba(220, 38, 38, 0)');
      }
      ctx.beginPath();
      ctx.arc(item.sx, item.sy, rFoton, 0, Math.PI * 2);
      ctx.fillStyle = gradFoton;
      ctx.fill();

      ctx.beginPath();
      ctx.arc(item.sx, item.sy, rHorizonte, 0, Math.PI * 2);
      ctx.fillStyle = '#000000';
      ctx.fill();
      ctx.lineWidth = isEsferaInterior ? 1.15 : 0.8;
      ctx.strokeStyle = paleta === 'negativo' ? `rgba(243,244,246,${0.8 * vis})` : `rgba(250,204,21,${0.82 * vis})`;
      ctx.stroke();
    }
  });

  // 5. CONCENTRACIÓN LUMINOSA DEL BIG BANG EN EL PUNTO CERO (CÍRCULO DE PUNTOS BRILLANTES)
  if (factorPuntoCero > 0.05) {
    let rCirculoBigBang = radioVisualEsfera * (0.28 - factorPuntoCero * 0.06);

    // Resplandor cálido de fondo dentro del círculo concentrado
    let gradBB = ctx.createRadialGradient(0, 0, rCirculoBigBang * 0.05, 0, 0, rCirculoBigBang * 1.15);
    if (paleta === 'negativo') {
      gradBB.addColorStop(0, `rgba(255, 255, 255, ${0.55 * factorPuntoCero})`);
      gradBB.addColorStop(0.7, `rgba(200, 210, 225, ${0.22 * factorPuntoCero})`);
      gradBB.addColorStop(1, 'rgba(0, 0, 0, 0)');
    } else {
      gradBB.addColorStop(0, `rgba(255, 248, 200, ${0.65 * factorPuntoCero})`);
      gradBB.addColorStop(0.55, `rgba(249, 115, 22, ${0.32 * factorPuntoCero})`);
      gradBB.addColorStop(1, 'rgba(220, 38, 38, 0)');
    }
    ctx.beginPath();
    ctx.arc(0, 0, rCirculoBigBang * 1.15, 0, Math.PI * 2);
    ctx.fillStyle = gradBB;
    ctx.fill();

    // Contorno sutil del círculo de máxima concentración
    ctx.beginPath();
    ctx.arc(0, 0, rCirculoBigBang, 0, Math.PI * 2);
    ctx.strokeStyle = paleta === 'negativo'
      ? `rgba(255, 255, 255, ${0.35 * factorPuntoCero})`
      : `rgba(253, 224, 71, ${0.38 * factorPuntoCero})`;
    ctx.lineWidth = 1.2;
    ctx.stroke();

    // Enjambre de 260 puntitos incandescentes concentrados en el círculo
    puntosBigBang.forEach(pb => {
      let vibX = Math.cos(simTime * 3.5 * pb.vel + pb.fase) * 0.05;
      let vibY = Math.sin(simTime * 3.8 * pb.vel + pb.fase) * 0.05;
      let p = proyectar3D(pb.x + vibX, pb.y + vibY, pb.z * 0.45, yaw, pitch, fovDist);
      let px = p.x * rCirculoBigBang;
      let py = p.y * rCirculoBigBang;

      // Mantener todos los puntitos estrictamente dentro del círculo del Big Bang
      let dC = Math.hypot(px, py);
      if (dC > rCirculoBigBang * 0.96) {
        px *= (rCirculoBigBang * 0.96) / dC;
        py *= (rCirculoBigBang * 0.96) / dC;
      }

      let destello = 0.65 + 0.35 * Math.sin(simTime * 6 + pb.fase);
      let radioPunto = (isEsferaInterior ? pb.sz * 1.35 : pb.sz * 0.95) * (0.7 + 0.5 * factorPuntoCero);

      ctx.beginPath();
      ctx.arc(px, py, radioPunto, 0, Math.PI * 2);
      if (paleta === 'negativo') {
        ctx.fillStyle = `rgba(255, 255, 255, ${factorPuntoCero * destello})`;
      } else if (pb.temp > 0.78) {
        ctx.fillStyle = `rgba(255, 252, 220, ${factorPuntoCero * destello})`;
      } else if (pb.temp > 0.58) {
        ctx.fillStyle = `rgba(253, 224, 71, ${factorPuntoCero * destello})`;
      } else {
        ctx.fillStyle = `rgba(249, 115, 22, ${factorPuntoCero * destello})`;
      }
      ctx.fill();
    });
  }

  ctx.restore();
  ctx.restore();
}

function loop(ts) {
  ajustarViewport();
  if (!lastTs) lastTs = ts;
  let dt = (ts - lastTs) / 1000;
  lastTs = ts;

  if (playing) {
    simTime += dt * escala;
    let factorVelCiclo = (direccion === -1 && radioActual < 1.3) ? (1.0 + (1.3 - radioActual) * 1.1) : 1.0;
    radioActual += direccion * 0.017 * dt * escala * factorVelCiclo;

    if (radioActual >= 2.50) {
      radioActual = 2.50;
      direccion = -1;
      document.getElementById('sel-ciclo').value = "-1";
    }
    if (radioActual <= 0.05) {
      radioActual = 0.05;
      sonarRebotePuntoCero();
      direccion = 1;
      document.getElementById('sel-ciclo').value = "1";
    }
  }

  const R = radioActual;
  if (playing && audioActivo && oscFondo && audioCtx) {
    let freqBase = 44 + (2.5 - R) * 18;
    oscFondo.frequency.setTargetAtTime(freqBase, audioCtx.currentTime, 0.1);
    oscSub.frequency.setTargetAtTime(freqBase * 0.5, audioCtx.currentTime, 0.1);
    oscArmonico.frequency.setTargetAtTime(freqBase * 2.0, audioCtx.currentTime, 0.1);
  }

  document.getElementById('reloj').innerText = formatClock(simTime);
  document.getElementById('lbl-radio').innerText = R.toFixed(2) + 'x';
  document.getElementById('lbl-zoom-det').innerText = 'x' + zoomDetalle.toFixed(1);

  const elFase = document.getElementById('lbl-fase');
  if (R <= 0.18) {
    elFase.innerText = '✨ Punto Cero: Puntitos Concentrados (Big Bang)';
    elFase.style.color = '#facc15';
  } else if (direccion === 1 && R < 0.70) {
    elFase.innerText = '🌱 Siembra Rápida de Semillas AN';
    elFase.style.color = '#34d399';
  } else if (direccion === 1 && R < 1.95) {
    elFase.innerText = '🌀 Engorde y Fusiones Jerárquicas';
    elFase.style.color = '#fb923c';
  } else if (direccion === 1) {
    elFase.innerText = '⚫ Bolsas Saturadas y Gruesas — Límite';
    elFase.style.color = '#f87171';
  } else if (direccion === -1 && R > 0.46) {
    elFase.innerText = '⚡ Implosión y Golpe de Ariete';
    elFase.style.color = '#38bdf8';
  } else {
    elFase.innerText = '🔥 Disolución Total en Materia Pura';
    elFase.style.color = '#ef4444';
  }

  const elTiempo = document.getElementById('estado-tiempo');
  if (R <= 0.25) {
    elTiempo.innerText = '💥 Densidad Máxima Sin Horizontes';
    elTiempo.style.color = '#facc15';
  } else if (zoomDetalle > 1.8) {
    elTiempo.innerText = '⏳ Horizonte Tenso (Tiempo Frenado)';
    elTiempo.style.color = '#facc15';
  } else {
    elTiempo.innerText = '▶️ Flujo Relajado (Escala Local)';
    elTiempo.style.color = '#34d399';
  }

  renderVista(ctxM, cMacro.width, cMacro.height, false);
  renderVista(ctxZ, cZoom.width, cZoom.height, true);

  requestAnimationFrame(loop);
}
requestAnimationFrame(loop);
</script>
</body>
</html>
"""

// NexuZ: guía de la demo. Oscurece la página y señala dónde hacer clic, pantalla por pantalla.
// Para cambiar los textos edita solo PASOS (sel = elemento señalado; sin sel, la tarjeta va centrada;
// clic = el paso espera un clic en ese elemento). Guía completa: web/COMO_FUNCIONA.md, «Guía de la demo».
const PASOS = {
  inicio: [
    { titulo: "Bienvenida a NexuZ",
      texto: "NexuZ convierte una pregunta vaga en un <b>mapa de estudio</b> y una lista de lectura corta. Busca documentos, los agrupa y aprende de lo que tú eliges.<p class='guia-frase'>NexuZ filtra y acerca, no juzga.</p>" },
    { sel: "#pasos", titulo: "Los 5 pasos",
      texto: "Estos chips te dicen dónde vas: Pregunta → Búsqueda → Enfoque → Tarjetas → Mapa. El morado es la pantalla actual." },
    { sel: "#demo", titulo: "Estás en la demo",
      texto: "Aquí no corre Python: se recorren sesiones ya calculadas. Tus clics funcionan, pero no cambian el resultado." },
    { sel: "#historial .sesion", clic: true, titulo: "Empieza aquí",
      texto: "Haz clic en una sesión del historial para abrirla. Cada una es un tema real ya buscado en OpenAlex." },
  ],
  enfoque: [
    { sel: "#opciones .caja", titulo: "Un grupo de documentos",
      texto: "NexuZ juntó los documentos parecidos en grupos con <b>K-means</b>. Cada caja es un grupo; abajo ves algunos de sus títulos." },
    { sel: "#enfoque .panel", titulo: "Mapa de los documentos",
      texto: "Cada punto es un documento y su <b>color es su grupo</b>. Puntos cercanos hablan de cosas parecidas." },
    { sel: "#opciones", clic: true, titulo: "Elige un enfoque",
      texto: "Haz clic en el enfoque que más se acerque a lo que buscas. No hay respuesta mala: solo orienta las tarjetas." },
  ],
  tarjetas: [
    { sel: "#tarjeta", titulo: "Una tarjeta = un documento",
      texto: "Título (abre la fuente), año, tipo y resumen. Tú decides si te sirve; NexuZ no lo califica." },
    { sel: "#tituloRonda", titulo: "3 rondas",
      texto: "La <b>ronda 1 es a ciegas</b>: no sabes qué grupo trajo cada documento. En las rondas 2 y 3 NexuZ aprende de lo que dejas y tiras con <b>Rocchio</b> y te acerca lo parecido." },
    { sel: "#tarjetas .botones", titulo: "Botones y teclas",
      texto: "<kbd>→</kbd> Me lo quedo · <kbd>←</kbd> Basura · <kbd>↑</kbd> Saltar · <kbd>↓</kbd> Deshacer. También puedes arrastrar la tarjeta a un lado." },
    { sel: "#tarjetas button.si", clic: true, titulo: "Tu turno",
      texto: "Haz clic en «Me lo quedo» (o pulsa <kbd>→</kbd>). Al acabarse las tarjetas sigue la otra ronda; «Ver resultado ya» salta al mapa." },
  ],
  resultado: [
    { sel: "#red", titulo: "Grafo de conceptos",
      texto: "Al centro, tu pregunta; alrededor, los conceptos (color = grupo). <b>Arrastra</b> los nodos, haz <b>zoom con la rueda</b> y da <b>clic</b> a un concepto para resaltar los artículos que lo tienen." },
    { sel: "#lectura", titulo: "Lista de lectura corta",
      texto: "Pocos artículos y sin repetir: NexuZ los elige con <b>MMR</b> (cercanos a lo que dejaste y distintos entre sí)." },
    { sel: "#resultado .acciones", titulo: "Exportar",
      texto: "En la app instalada guardas .md, .bib y .ris. En la demo no se exporta: instala NexuZ desde el Manual." },
    { titulo: "¡Listo!",
      texto: "Ese es el recorrido. Abre otra sesión con la marca NexuZ de arriba o vuelve a ver esta guía con el botón «Guía»." },
  ],
};

// Ojo: comparte el ámbito global con app.js; por eso las funciones llevan «Guia»/«Paso»/«Foco» en el nombre.
const GUIA = DEMO || location.search.includes("guia");   // DEMO viene de app.js
const NO_MOSTRAR = "nexuz-guia-no";
let lista = [], k = 0, abierta = false, ultima = "";
const vistas = new Set();   // pantallas que ya mostraron su guía en esta visita

const capa = document.createElement("div");
capa.className = "guia";
capa.innerHTML = `<div class="guia-bloqueo"></div><div class="guia-foco"><span class="guia-mano">Haz clic aquí</span></div>
  <div class="guia-tarjeta" role="dialog" aria-live="polite"><p class="guia-cuenta"></p><h3></h3><div class="guia-texto"></div>
    <label class="casilla guia-casilla"><input type="checkbox"> No volver a mostrar</label>
    <div class="guia-botones"><button class="gris guia-saltar">Saltar</button><button class="guia-sig"></button></div></div>`;
const boton = document.createElement("button");
boton.className = "guia-boton";
boton.textContent = "? Guía";
const q = (s) => capa.querySelector(s);
const chico = () => matchMedia("(max-width: 640px)").matches;
const suave = () => !matchMedia("(prefers-reduced-motion: reduce)").matches;
const lim = (v, a, b) => Math.max(a, Math.min(v, b));

// Elemento del paso actual, solo si existe y se ve (getBoundingClientRect también sirve para <svg>).
function objetivoGuia() {
  const sel = lista[k]?.sel, el = sel && document.querySelector(sel), r = el && el.getBoundingClientRect();
  return r && r.width && r.height ? el : null;
}

function abrirGuia(pantalla) {
  lista = PASOS[pantalla] || PASOS.inicio.slice(0, 1);   // pantalla sin guía: la bienvenida
  abierta = true;
  capa.classList.add("abierta");
  irPaso(0);
}

function cerrarGuia() { abierta = false; capa.classList.remove("abierta"); }

function irPaso(n) {
  if (n >= lista.length) return cerrarGuia();
  k = Math.max(0, n);
  const paso = lista[k], ultimo = k === lista.length - 1;
  q(".guia-cuenta").textContent = `${k + 1} de ${lista.length}`;
  q("h3").textContent = paso.titulo;
  q(".guia-texto").innerHTML = paso.texto;
  q(".guia-sig").textContent = !ultimo ? "Siguiente →" : paso.clic ? "Entendido" : "Listo";
  capa.classList.toggle("guia-clic", !!paso.clic);   // en pasos de clic la página se puede tocar
  const el = objetivoGuia();
  if (el) {   // al centro de la ventana; si es muy alto (o en móvil), arriba
    const r = el.getBoundingClientRect(), arriba = chico() || r.height > innerHeight * 0.7;
    scrollTo({ top: r.top + scrollY - (arriba ? 30 : (innerHeight - r.height) / 2), behavior: suave() ? "smooth" : "auto" });
  }
  colocarFoco();
}

// Mueve el hueco iluminado sobre el elemento y pone la tarjeta del lado con más espacio.
function colocarFoco() {
  const el = objetivoGuia(), foco = q(".guia-foco"), t = q(".guia-tarjeta");
  const W = innerWidth, H = innerHeight, sx = scrollX, sy = scrollY;
  if (!el) {
    t.dataset.lado = foco.dataset.lado = "centro";
    return Object.assign(foco.style, { left: sx + W / 2 + "px", top: sy + H / 2 + "px", width: "0px", height: "0px" });
  }
  const r = el.getBoundingClientRect(), m = 8, tw = t.offsetWidth, th = t.offsetHeight;
  Object.assign(foco.style, { left: r.left + sx - m + "px", top: r.top + sy - m + "px",
    width: r.width + 2 * m + "px", height: r.height + 2 * m + "px" });
  const lado = H - r.bottom > th + 40 ? "abajo" : r.top > th + 40 ? "arriba"
    : W - r.right > tw + 40 ? "derecha" : r.left > tw + 40 ? "izquierda" : "dentro";
  let x = lim(r.left + r.width / 2 - tw / 2, 12, W - tw - 12), y = lim(r.top, 12, H - th - 12);
  if (lado === "abajo") y = r.bottom + 22;
  if (lado === "arriba") y = r.top - th - 22;
  if (lado === "derecha") x = r.right + 22;
  if (lado === "izquierda") x = r.left - tw - 22;
  if (lado === "dentro") y = lim(r.bottom - th - 16, 12, H - th - 12);
  t.dataset.lado = foco.dataset.lado = lado;
  Object.assign(t.style, { left: x + sx + "px", top: y + sy + "px" });
  t.style.setProperty("--fx", lim(r.left + r.width / 2 - x, 20, tw - 20) + "px");   // punta de la flecha
  t.style.setProperty("--fy", lim(r.top + r.height / 2 - y, 20, th - 20) + "px");
}

if (GUIA) {
  document.body.append(capa, boton);
  const casilla = q("input");
  try { casilla.checked = !!localStorage.getItem(NO_MOSTRAR); } catch { /* sin localStorage */ }
  casilla.onchange = () => { try { casilla.checked ? localStorage.setItem(NO_MOSTRAR, "1") : localStorage.removeItem(NO_MOSTRAR); } catch {} };
  q(".guia-saltar").onclick = cerrarGuia;
  q(".guia-sig").onclick = () => irPaso(k + 1);
  boton.onclick = () => abrirGuia(document.querySelector(".paso.activo")?.id);

  // Clic en el elemento señalado: la guía avanza y el clic sigue su camino hacia la app.
  document.addEventListener("click", (e) => {
    const el = abierta && lista[k].clic && objetivoGuia();
    if (el && el.contains(e.target)) irPaso(k + 1);
  }, true);

  // Teclas: Esc cierra, Enter/→ avanza, ← regresa. En captura, para que la tarjeta de atrás no se mueva.
  addEventListener("keydown", (e) => {
    if (!abierta) return;
    if (e.key === "Escape") return cerrarGuia();
    const flecha = e.key.startsWith("Arrow");
    if (lista[k].clic) {   // la persona ya puede actuar: la tecla también le llega a la app
      if (e.key === "Enter") e.preventDefault();
      if (e.key === "Enter" || flecha) irPaso(k + 1);
      return;
    }
    if (e.key === "Enter" || e.key === "ArrowRight") irPaso(k + 1);
    else if (e.key === "ArrowLeft") irPaso(k - 1);
    else if (!flecha) return;
    e.preventDefault();
    e.stopImmediatePropagation();
  }, true);

  addEventListener("resize", () => abierta && colocarFoco());

  // Sondeo ligero: mostrar() de app.js cambia la clase "activo"; cada pantalla abre su guía la primera vez.
  setInterval(() => {
    const p = document.querySelector(".paso.activo")?.id;
    if (p !== ultima) {
      ultima = p;
      let apagada = false;
      try { apagada = !!localStorage.getItem(NO_MOSTRAR); } catch {}
      if (PASOS[p] && !vistas.has(p) && !apagada) { vistas.add(p); abrirGuia(p); }
      else if (abierta) cerrarGuia();
    }
    if (abierta) colocarFoco();
  }, 300);
}

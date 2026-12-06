// NexuZ v3: la página por pasos. Python hace todo el cálculo; aquí solo se pinta y se pregunta.
const INTENCIONES = {
  estudiante: { entender: "Entender el tema", formula: "Una fórmula o método", ejemplos: "Ejemplos y aplicaciones" },
  cientifico: { ya_lo_hizo: "¿Alguien ya lo hizo?", como_lo_hicieron: "¿Cómo lo hicieron?", validar: "Validar mi método" },
};
const COLORES = ["#a88bfa", "#4fc1ff", "#f0b429", "#3fb950", "#f778ba", "#ff7b72"];
const $ = (id) => document.getElementById(id);
const esc = (t) => String(t ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
let modo = "", id = "", mazo = [], pos = 0, elegidas = [], red = null;

// Demo (GitHub Pages no corre Python): lee respuestas ya calculadas de demo/<sesión>/ en vez de preguntar al servidor.
const DEMO = location.hostname.endsWith("github.io") || location.search.includes("demo");
let rondaDemo = 0;
function archivoDemo(ruta, datos) {
  if (ruta === "/historial") return "demo/sesiones.json";
  if (ruta === "/abrir") { rondaDemo = 0; return `demo/${id}/enfoque.json`; }
  if (ruta === "/elegir") return `demo/${id}/tarjetas1.json`;
  if (ruta === "/ronda") return `demo/${id}/${datos.terminar ? "resultado" : ["tarjetas2", "tarjetas3", "resultado"][rondaDemo++] || "resultado"}.json`;
  if (ruta === "/resultado") return `demo/${id}/resultado.json`;
}

async function pedir(ruta, datos = {}) {
  if (DEMO) {
    const archivo = archivoDemo(ruta, datos);
    const r = archivo ? await fetch(archivo).then((x) => x.json())
      : { error: "En la demo solo se recorren sesiones ya calculadas. Para buscar tus propios temas instala NexuZ (ver el Manual)." };
    $("aviso").style.display = r.error ? "block" : "none";
    $("aviso").textContent = r.error || "";
    return r.error ? null : r;
  }
  const r = await fetch(ruta, { method: "POST", body: JSON.stringify({ id, ...datos }) }).then((x) => x.json())
    .catch(() => ({ error: "NexuZ no responde: abre NexuZ.bat y deja abierta su ventana negra." }));
  $("aviso").style.display = r.error ? "block" : "none";
  $("aviso").className = r.sin_saldo ? "grande" : "";   // 429: aviso grande, la página no se congela
  $("aviso").textContent = r.error || "";
  return r.error ? null : r;
}

function mostrar(paso, avance) {
  document.querySelectorAll(".paso").forEach((s) => s.classList.toggle("activo", s.id === paso));
  $("progreso").style.width = avance + "%";
  const orden = [...document.querySelectorAll("#pasos span")].map((e) => e.dataset.paso);   // chips de arriba
  document.querySelectorAll("#pasos span").forEach((e, k) => {
    e.classList.toggle("actual", e.dataset.paso === paso);
    e.classList.toggle("hecho", k < orden.indexOf(paso));
  });
  window.scrollTo(0, 0);
}

// Verde = acceso abierto, morado = de pago. Sin dato (caché vieja) no se pinta.
const insignia = (d) => d.acceso_abierto == null ? ""
  : d.acceso_abierto ? '<span class="insignia abierto">acceso abierto</span>' : '<span class="insignia pago">de pago</span>';

async function inicio() {
  id = "";
  mostrar("inicio", 0);
  if (DEMO) { $("demo").style.display = "block"; $("demo").textContent = "Demo con sesiones ya calculadas: abre una del historial. Tus clics no cambian el resultado."; }
  const sesiones = await pedir("/historial");
  if (sesiones && sesiones.length)
    $("historial").innerHTML = sesiones.map((s) =>
      `<div class="sesion" onclick="abrir('${s.id}')"><b>${esc(s.pregunta)}</b> <span class="nota">· ${s.fecha} · ${s.modo} · ${s.paso || ""}</span></div>`).join("");
}

function elegirModo(m) {
  modo = m;
  $("titulo1").textContent = m === "estudiante" ? "¿Qué estudiamos hoy?" : "¿Qué investigamos hoy?";
  $("intencion").innerHTML = Object.entries(INTENCIONES[m]).map(([k, v]) => `<option value="${k}">${v}</option>`).join("");
  $("cajaNivel").style.display = m === "estudiante" ? "block" : "none";
  mostrar("paso1", 10);
}

// Paso 1: búsqueda amplia (~100 documentos).
async function buscar() {
  if (!$("pregunta").value.trim()) return;
  $("textoEspera").textContent = "Buscando documentos…";
  mostrar("espera", 15);
  const datos = { modo, nivel: modo === "estudiante" ? $("nivel").value : "", abierto: $("abierto").checked,
    fuentes_extra: [...document.querySelectorAll(".extra:checked")].map((c) => c.value) };
  ["pregunta", "intencion", "tipo", "desde", "hasta", "idioma", "pais"].forEach((k) => (datos[k] = $(k).value.trim()));
  datos.pais = datos.pais.toLowerCase();
  const s = await pedir("/nueva", datos);
  if (!s) return mostrar("paso1", 10);
  id = s.id;
  enfoque(false);
}

// Paso 2: K-means + una llamada al LLM. "Seguir sin LLM" pide lo mismo con la pregunta fija.
async function enfoque(sinLlm) {
  $("textoEspera").textContent = "Agrupando documentos y pidiendo al LLM la pregunta de enfoque (puede tardar ~1 min).";
  mostrar("espera", 25);
  const v = await pedir("/enfoque", { sin_llm: sinLlm });
  if (v && $("espera").classList.contains("activo")) pintarEnfoque(v);   // la que llegue primero
}

function pintarEnfoque(v) {
  $("preguntaEnfoque").textContent = v.pregunta.pregunta;
  $("origenEnfoque").textContent = v.pregunta.generado_por_llm ? "Pregunta redactada por el LLM [generado]." : "Pregunta fija (sin LLM), con las etiquetas de K-means.";
  $("opciones").innerHTML = v.pregunta.opciones.map((o, k) =>
    `<div class="caja clic" style="border-left:6px solid ${COLORES[k]}" onclick="elegir(${k})"><b>${esc(o.texto)}</b>
     <div class="nota">${esc(v.grupos[k]?.titulos.join(" · "))}</div></div>`).join("");
  const xs = v.puntos.map((p) => p[0]), ys = v.puntos.map((p) => p[1]);
  const a100 = (a, m, M) => (100 * (a - m)) / (M - m || 1);   // escala a 0-100
  $("mapa").innerHTML = v.puntos.map((p) =>
    `<circle cx="${a100(p[0], Math.min(...xs), Math.max(...xs))}" cy="${a100(p[1], Math.min(...ys), Math.max(...ys))}" r="1.6" fill="${COLORES[p[2]]}"/>`).join("");
  mostrar("enfoque", 35);
}

async function elegir(k) { pintar(await pedir("/elegir", { opcion: k })); }

// Pasos 3 y 4: tarjetas. Ronda 1 = pozo a ciegas; rondas 2-3 = Rocchio.
function pintarTarjetas(v) {
  mazo = v.tarjetas; pos = 0; elegidas = [];
  $("tituloRonda").textContent = `Ronda ${v.ronda} de 3`;
  $("avisoRonda").textContent = v.aviso
    ? `Dejaste más de: ${v.aviso.suben.join(", ")}. Tiraste más de: ${v.aviso.bajan.join(", ")}.`
    : "Ronda a ciegas: decide sin saber quién trajo cada documento.";
  mostrar("tarjetas", 45 + 15 * (v.ronda - 1));
  pintarTarjeta();
}

function pintarTarjeta() {
  const d = mazo[pos];
  if (!d) return terminarRonda(false);
  $("cuenta").textContent = `${pos + 1} de ${mazo.length}`;
  $("tarjeta").className = "caja";
  $("tarjeta").innerHTML = `<h3><a href="${esc(d.enlace)}" target="_blank">${esc(d.titulo)}</a></h3>
    <p class="nota">${d.anio || ""} · ${esc(d.tipo || "tipo ?")} · ${esc(d.fuente || "")} ${insignia(d)}</p><p>${esc(d.resumen) || "<i>Sin resumen.</i>"}</p>`;
}

function mover(destino) {
  if (!mazo[pos]) return;
  elegidas.push({ i: mazo[pos].i, destino });
  $("tarjeta").className = "caja " + { tirados: "basura", dejados: "queda", saltados: "salta" }[destino];
  pos++;
  setTimeout(pintarTarjeta, 350);   // espera la animación
}

function deshacer() {
  if (!elegidas.length) return;
  elegidas.pop(); pos--;
  pintarTarjeta();
}

async function terminarRonda(terminar) {
  const de = (x) => elegidas.filter((e) => e.destino === x).map((e) => e.i);
  pintar(await pedir("/ronda", { dejados: de("dejados"), tirados: de("tirados"), terminar }));
}

// Flechas: ← basura, → me lo quedo, ↑ saltar, ↓ deshacer. También se puede arrastrar.
document.addEventListener("keydown", (e) => {
  if (!$("tarjetas").classList.contains("activo")) return;
  const destino = { ArrowLeft: "tirados", ArrowRight: "dejados", ArrowUp: "saltados" }[e.key];
  if (destino || e.key === "ArrowDown") e.preventDefault();   // que las flechas no muevan la página
  if (destino) mover(destino);
  if (e.key === "ArrowDown") deshacer();
});
let inicioX = 0;
$("tarjeta").addEventListener("dragstart", (e) => (inicioX = e.clientX));
$("tarjeta").addEventListener("dragend", (e) => {
  const dx = e.clientX - inicioX;
  if (Math.abs(dx) > 80) mover(dx > 0 ? "dejados" : "tirados");
});

// Paso 5: grafo de conceptos (izquierda) y lista de lectura MMR (derecha).
async function resultado() {
  $("valorConceptos").textContent = $("conceptos").value;
  const v = await pedir("/resultado", { n: $("n").value, conceptos: $("conceptos").value });
  if (DEMO && v.red) recortarDemo(v, +$("n").value, +$("conceptos").value);
  pintar(v);
}

// En la demo el resultado viene ya calculado (40 conceptos, 10 artículos): los controles solo recortan.
function recortarDemo(v, n, k) {
  v.lista = v.lista.slice(0, n); v.n = n; v.conceptos = k;
  v.red.nodos = v.red.nodos.filter((x) => x.id <= k);   // vienen de mayor a menor; el 0 es la pregunta
  v.red.nexos = v.red.nexos.filter((e) => e.desde <= k && e.hasta <= k);
}

function pintarResultado(v) {
  mostrar("resultado", 90);   // antes del grafo: vis no dibuja en un contenedor oculto
  $("tituloResultado").textContent = "Tu mapa de estudio";
  $("n").value = v.n; $("conceptos").value = v.conceptos; $("valorConceptos").textContent = v.conceptos;
  const doc = (d) => `<div class="doc"><a href="${esc(d.enlace)}" target="_blank">${esc(d.titulo)}</a> ${insignia(d)}
    <div class="nota">${d.anio || ""} · ${esc(d.tipo || "")}${d.por_que ? " · por qué leerlo: " + esc(d.por_que.join(", ")) : ""}</div></div>`;
  $("lectura").innerHTML = v.lista.map(doc).join("") +
    (v.pago.length ? "<h3>Fuentes de pago (tu clave)</h3>" + v.pago.map(doc).join("") : "");
  const corto = (t) => (t.length > 34 ? t.slice(0, 32) + "…" : t);   // la pregunta central puede ser larga
  const nodos = v.red.nodos.map((n) => ({ id: n.id, label: corto(n.label), value: n.tamano,
    color: n.grupo < 0 ? "#ffffff" : COLORES[n.grupo], font: { color: "#e7e5e0", face: "Atkinson Hyperlegible", size: n.grupo < 0 ? 20 : 15 } }));
  // Nexo a la pregunta: más corto cuanto más se repite el concepto.
  const nexos = v.red.nexos.map((e) => ({ from: e.desde, to: e.hasta, value: e.desde ? e.juntos : 1,
    length: e.desde ? undefined : 90 + 900 / e.juntos, title: `juntos en ${e.juntos}`, color: { color: "#3a3f4f", highlight: "#a88bfa", hover: "#4fc1ff" } }));
  red = new vis.Network($("red"), { nodes: nodos, edges: nexos },
    { nodes: { shape: "dot", scaling: { min: 6, max: 30 }, borderWidth: 0 }, edges: { smooth: false, scaling: { min: 1, max: 5 } },
      physics: { barnesHut: { gravitationalConstant: -9000, springLength: 140, avoidOverlap: 0.5 }, stabilization: { iterations: 300 } },
      interaction: { hover: true } });
  red.once("stabilizationIterationsDone", () => { red.setOptions({ physics: false }); red.fit({ animation: true }); });   // quieto tras acomodarse
  red.on("click", (p) => resaltar(p.nodes.length ? v.red.nodos[p.nodes[0]].label : ""));
}

// Clic en un concepto: se resaltan los artículos de la lista que lo tienen (título o por qué).
function resaltar(concepto) {
  document.querySelectorAll("#lectura .doc").forEach((d) =>
    d.classList.toggle("luz", !!concepto && d.textContent.toLowerCase().includes(concepto.toLowerCase())));
}

async function exportar() {
  if (DEMO) return ($("archivos").textContent = "En la demo no se exporta: instala NexuZ para guardar .md, .bib y .ris.");
  const r = await pedir("/exportar");
  if (r) { $("archivos").textContent = "Guardado en: " + r.archivos.join(" · "); $("progreso").style.width = "100%"; }
}

function bajarPng() {
  const a = document.createElement("a");
  a.href = red.canvas.frame.canvas.toDataURL("image/png");
  a.download = `nexuz_${id}.png`;
  a.click();
}

// Retomar: cada respuesta trae su "paso" y se pinta donde iba.
function pintar(v) {
  if (!v) return;
  if (v.paso === "buscado") return enfoque(false);
  ({ enfoque: pintarEnfoque, tarjetas: pintarTarjetas, resultado: pintarResultado })[v.paso](v);
}

async function abrir(sesion) { id = sesion; pintar(await pedir("/abrir")); }

inicio();

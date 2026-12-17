// ============================================================
// Portfólio · Lucas Monaco
// ============================================================

const html = document.documentElement;

const TITULOS = {
  pt: "Lucas Monaco | Application Security & Desenvolvedor Full Stack",
  en: "Lucas Monaco | Application Security & Full Stack Developer"
};

function aplicarIdioma(idioma) {
  html.dataset.lang = idioma;
  html.lang = idioma === "en" ? "en" : "pt-BR";
  document.title = TITULOS[idioma];
  document.querySelectorAll("[data-alt-pt]").forEach(el => {
    const texto = idioma === "en" ? el.dataset.altEn : el.dataset.altPt;
    if (el.tagName === "IMG") el.alt = texto;
    else el.setAttribute("aria-label", texto);
  });
}

function idiomaInicial() {
  try {
    const salvo = localStorage.getItem("idioma");
    if (salvo === "pt" || salvo === "en") return salvo;
  } catch (e) {}
  return (navigator.language || "pt").toLowerCase().startsWith("pt") ? "pt" : "en";
}

aplicarIdioma(idiomaInicial());

document.getElementById("idiomaBtn").addEventListener("click", () => {
  const novo = html.dataset.lang === "pt" ? "en" : "pt";
  aplicarIdioma(novo);
  try { localStorage.setItem("idioma", novo); } catch (e) {}
});

//Menu do celular
const menuBtn = document.getElementById("menuBtn");
const nav = document.getElementById("nav");

menuBtn.addEventListener("click", () => {
  const aberto = nav.classList.toggle("aberto");
  menuBtn.setAttribute("aria-expanded", aberto);
});

nav.addEventListener("click", e => {
  if (e.target.closest("a")) {
    nav.classList.remove("aberto");
    menuBtn.setAttribute("aria-expanded", "false");
  }
});

//Imagem ampliada
const ampliada = document.getElementById("ampliada");
const imgAmpliada = document.getElementById("imgAmpliada");

document.querySelectorAll("[data-ampliar]").forEach(botao => {
  botao.addEventListener("click", () => {
    const miniatura = botao.querySelector("img");
    imgAmpliada.src = botao.dataset.ampliar;
    imgAmpliada.alt = miniatura ? miniatura.alt : "";
    ampliada.showModal();
  });
});

document.getElementById("fecharAmpliada").addEventListener("click", () => ampliada.close());

ampliada.addEventListener("click", e => {
  if (e.target === ampliada) ampliada.close();
});

//Terminal sendo digitado + boneco digitando
const terminalCorpo = document.getElementById("terminalCorpo");
const boneco = document.getElementById("boneco");
const semAnimacao = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

if (terminalCorpo && boneco && !semAnimacao) {
  const linhas = [...terminalCorpo.querySelectorAll(".ln")];
  const INTERVALO_MS = 380;
  let atual = 0;

  terminalCorpo.classList.add("digitando");
  boneco.classList.add("digitando");

  const timer = setInterval(() => {
    linhas[atual].classList.add("visivel");
    atual++;
    if (atual >= linhas.length) {
      clearInterval(timer);
      boneco.classList.remove("digitando");
    }
  }, INTERVALO_MS);
}

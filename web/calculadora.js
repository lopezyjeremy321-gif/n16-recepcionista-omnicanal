// Calculadora «llamadas perdidas → ingresos». Misma lógica que recepcionista/calculadora.py (los tests comparan con node).
// Todo se calcula en el navegador; los valores iniciales son SUPUESTOS de demostración que el dueño cambia por los suyos.
"use strict";
const N16 = {
  num(x, lo, hi) {
    let v = Number(x);
    if (!Number.isFinite(v)) v = 0;
    return Math.min(hi, Math.max(lo, v));
  },
  r1(x) { return Math.floor(x * 10 + 0.5) / 10; },
  r0(x) { return Math.floor(x + 0.5); },
  calcular(c, contactos, pctPerdidas, pctResponden, pctCierre, ticket, pctMargen, plan) {
    const L = c.LIMITES;
    const n = N16.num(contactos, L.contactos_semana[0], L.contactos_semana[1]);
    const pp = N16.num(pctPerdidas, 0, 100);
    const pr = N16.num(pctResponden, 0, 100);
    const pc = N16.num(pctCierre, 0, 100);
    const t = N16.num(ticket, L.ticket[0], L.ticket[1]);
    const pm = N16.num(pctMargen, 0, 100);
    const p = Object.prototype.hasOwnProperty.call(c.PLANES, plan) ? c.PLANES[plan] : c.PLANES.completo;
    const perdidas = n * pp / 100 * c.SEMANAS_MES;
    const conversaciones = perdidas * pr / 100;
    const trabajos = conversaciones * pc / 100;
    const ingresos = trabajos * t;
    const ganancia = ingresos * pm / 100;
    const neto = ganancia - p.mensual;
    const porTrabajo = t * pm / 100;
    return {
      perdidas_mes: N16.r1(perdidas),
      conversaciones_mes: N16.r1(conversaciones),
      trabajos_mes: N16.r1(trabajos),
      ingresos_mes: N16.r0(ingresos),
      ganancia_mes: N16.r0(ganancia),
      mensual: p.mensual,
      neto_mes: N16.r0(neto),
      meses_montaje: neto > 0 ? N16.r1(p.montaje / neto) : null,
      trabajos_equilibrio: porTrabajo > 0 ? N16.r1(p.mensual / porTrabajo) : null,
      supera_conversaciones: conversaciones > p.conversaciones,
    };
  },
};
if (typeof module !== "undefined") module.exports = N16;

if (typeof document !== "undefined") {
  const f = document.getElementById("calc");
  if (f) {
    const c = JSON.parse(document.getElementById("datos-calc").textContent);
    const es = document.documentElement.lang === "es";
    const loc = es ? "es-ES" : "en-US";
    const usd = (x) => (x < 0 ? "−" : "") + "US$" + Math.abs(x).toLocaleString(loc, { useGrouping: "always", maximumFractionDigits: 0 });
    const dec = (x) => x.toLocaleString(loc, { useGrouping: "always", maximumFractionDigits: 1 });
    const T = c.textos;
    const leer = () => {
      const d = new FormData(f);
      return N16.calcular(c, d.get("contactos_semana"), d.get("pct_perdidas"), d.get("pct_responden"), d.get("pct_cierre"), d.get("ticket"), d.get("pct_margen"), d.get("plan"));
    };
    const poner = (id, txt) => { document.getElementById(id).textContent = txt; };
    const pintar = () => {
      const r = leer();
      poner("o-perdidas", dec(r.perdidas_mes));
      poner("o-conversaciones", dec(r.conversaciones_mes));
      poner("o-trabajos", dec(r.trabajos_mes));
      poner("o-ingresos", usd(r.ingresos_mes));
      poner("o-ganancia", usd(r.ganancia_mes));
      poner("o-mensual", usd(r.mensual));
      poner("o-neto", usd(r.neto_mes));
      poner("o-montaje", r.meses_montaje === null ? T.no_recupera : T.meses.replace("{m}", dec(r.meses_montaje)));
      poner("o-equilibrio", r.trabajos_equilibrio === null ? "—" : T.trabajos.replace("{t}", dec(r.trabajos_equilibrio)));
      const aviso = document.getElementById("o-aviso");
      aviso.hidden = !r.supera_conversaciones;
      document.getElementById("o-neto").classList.toggle("negativo", r.neto_mes < 0);
    };
    f.addEventListener("input", (ev) => {
      if (ev.target.name !== "plan") document.querySelectorAll("[data-preset]").forEach((x) => x.setAttribute("aria-pressed", "false"));
      pintar();
    });
    f.addEventListener("change", pintar);
    document.querySelectorAll("[data-preset]").forEach((b) => {
      b.addEventListener("click", () => {
        const s = c.SUPUESTOS[b.dataset.preset];
        for (const k of c.CAMPOS) f.elements[k].value = s[k];
        document.querySelectorAll("[data-preset]").forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
        pintar();
      });
    });
    f.addEventListener("submit", (ev) => ev.preventDefault());
    pintar();
  }
}

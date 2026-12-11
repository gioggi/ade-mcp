// Filtro sul titolo per la pagina "Tutti i documenti" del sito statico.
(function () {
  var campo = document.querySelector("[data-filtro]");
  if (!campo) return;
  var elenco = document.getElementById(campo.getAttribute("data-filtro"));
  var conteggio = document.getElementById("conteggio");
  var voci = Array.prototype.slice.call(elenco.querySelectorAll("li[data-testo]"));

  function normalizza(testo) {
    return testo.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  }

  var testi = voci.map(function (voce) { return normalizza(voce.getAttribute("data-testo")); });

  function filtra() {
    var parole = normalizza(campo.value).split(/\s+/).filter(Boolean);
    var visibili = 0;
    voci.forEach(function (voce, i) {
      var ok = parole.every(function (parola) { return testi[i].indexOf(parola) !== -1; });
      voce.hidden = !ok;
      if (ok) visibili += 1;
    });
    conteggio.textContent = visibili + (visibili === 1 ? " documento" : " documenti");
  }

  campo.addEventListener("input", filtra);
  var q = new URLSearchParams(window.location.search).get("q");
  if (q) { campo.value = q; }
  filtra();
})();

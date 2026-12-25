/* Quando il manuale sta nel pannello Guida di Facile Next, il programma non riceve i tasti premuti qui dentro:
   F1 ed Esc si passano a lui, che chiude il pannello. Il messaggio non contiene altro. */
if (window.parent !== window) {
  window.addEventListener("keydown", function (e) {
    if (e.key !== "F1" && e.key !== "Escape") return;
    // Esc dentro la ricerca del manuale chiude la ricerca, non il pannello
    var ricerca = document.getElementById("__search");
    if (e.key === "Escape" && ricerca && ricerca.checked) return;
    e.preventDefault();
    window.parent.postMessage({ guida: e.key }, "*");
  }, true);
}

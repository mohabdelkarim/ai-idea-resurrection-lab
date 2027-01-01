// Optional local integration point. No identifiers, storage or outbound requests.
(() => {
  function emit(category) {
    document.dispatchEvent(new CustomEvent("lab:metric", {detail: {category}}));
  }
  emit(document.body.dataset.view);
  document.addEventListener("click", event => {
    const link = event.target.closest("a[href]");
    if (link && link.hostname === "github.com" && /\/issues\/\d+/.test(link.pathname)) {
      emit("source_click");
    }
  });
})();

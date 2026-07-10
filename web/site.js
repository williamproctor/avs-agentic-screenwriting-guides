(() => {
  const search = document.querySelector("[data-guide-search]");
  const cards = Array.from(document.querySelectorAll("[data-guide-card]"));
  const noResults = document.querySelector("[data-no-results]");

  if (search && cards.length) {
    const filterGuides = () => {
      const query = search.value.trim().toLowerCase();
      let visible = 0;

      cards.forEach((card) => {
        const matches = !query || card.textContent.toLowerCase().includes(query);
        card.hidden = !matches;
        if (matches) visible += 1;
      });

      if (noResults) {
        noResults.style.display = visible ? "none" : "block";
      }
    };

    search.addEventListener("input", filterGuides);
  }

  document.querySelectorAll(".mobile-series a").forEach((link) => {
    link.addEventListener("click", () => {
      const details = link.closest("details");
      if (details) details.open = false;
    });
  });
})();

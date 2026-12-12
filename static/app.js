(() => {
  // Theme toggle
  const savedTheme = localStorage.getItem("fakturnik_theme") || "light";
  document.documentElement.setAttribute("data-theme", savedTheme);
  const themeBtn = document.getElementById("btn-theme");
  if (themeBtn) {
    themeBtn.textContent = savedTheme === "dark" ? "☀️" : "🌙";
    themeBtn.addEventListener("click", () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      localStorage.setItem("fakturnik_theme", next);
      themeBtn.textContent = next === "dark" ? "☀️" : "🌙";
    });
  }

  // Load search index lazily for instant header search + dedicated search page
  const rootPrefix = document.documentElement.getAttribute("data-root") || "/";
  const currentLang = document.documentElement.getAttribute("data-lang") || "pl";
  let indexCache = null;

  async function loadIndex() {
    if (indexCache) return indexCache;
    try {
      const resp = await fetch(`${rootPrefix}search-index.json`);
      indexCache = await resp.json();
    } catch {
      indexCache = [];
    }
    return indexCache;
  }

  function norm(s) {
    return (s || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/ł/g, "l");
  }

  function searchItems(items, query, langFilter, catFilter) {
    const q = norm(query).trim();
    const terms = q ? q.split(/\s+/) : [];
    return items
      .filter((it) => !langFilter || it.lang === langFilter)
      .filter((it) => !catFilter || catFilter === "all" || it.category_slug === catFilter)
      .map((it) => {
        if (!terms.length) return { it, score: 1 };
        const hayTitle = norm(it.title);
        const hayKw = norm((it.keywords || []).join(" "));
        const hayDesc = norm(it.description + " " + (it.body_excerpt || ""));
        let score = 0;
        for (const t of terms) {
          if (hayTitle.includes(t)) score += 6;
          else if (hayKw.includes(t)) score += 4;
          else if (hayDesc.includes(t)) score += 2;
          else return { it, score: 0 };
        }
        return { it, score };
      })
      .filter((r) => r.score > 0)
      .sort((a, b) => b.score - a.score)
      .map((r) => r.it);
  }

  // Header instant search
  const headerInput = document.getElementById("header-search");
  const dropdown = document.getElementById("header-search-dropdown");
  if (headerInput && dropdown) {
    document.addEventListener("keydown", (e) => {
      if (e.key === "/" && document.activeElement?.tagName !== "INPUT" && document.activeElement?.tagName !== "TEXTAREA") {
        e.preventDefault();
        headerInput.focus();
      }
    });

    headerInput.addEventListener("input", async () => {
      const q = headerInput.value.trim();
      if (q.length < 2) {
        dropdown.classList.remove("open");
        dropdown.innerHTML = "";
        return;
      }
      const items = await loadIndex();
      const hits = searchItems(items, q, currentLang, "all").slice(0, 8);
      if (!hits.length) {
        dropdown.innerHTML = `<div class="search-item"><span>${currentLang === "uk" ? "Нічого не знайдено..." : "Brak wyników..."}</span></div>`;
      } else {
        dropdown.innerHTML = hits
          .map(
            (h) =>
              `<a class="search-item" href="${rootPrefix}${h.url}"><strong>${h.title}</strong><span>${h.category_name} · ${h.description}</span></a>`
          )
          .join("");
      }
      dropdown.classList.add("open");
    });

    document.addEventListener("click", (e) => {
      if (!e.target.closest(".search-wrap")) {
        dropdown.classList.remove("open");
      }
    });
  }

  // Dedicated search page
  const pageInput = document.getElementById("page-search-input");
  const pageResults = document.getElementById("page-search-results");
  const pageCount = document.getElementById("page-search-count");
  const catChips = document.querySelectorAll("[data-cat-chip]");

  if (pageInput && pageResults) {
    let activeCat = "all";
    const params = new URLSearchParams(window.location.search);
    if (params.get("q")) pageInput.value = params.get("q");
    if (params.get("cat")) activeCat = params.get("cat");

    async function renderPageSearch() {
      const items = await loadIndex();
      const hits = searchItems(items, pageInput.value, currentLang, activeCat);
      if (pageCount) {
        pageCount.textContent =
          currentLang === "uk"
            ? `Знайдено матеріалів: ${hits.length}`
            : `Znaleziono artykułów: ${hits.length}`;
      }
      pageResults.innerHTML = hits
        .map(
          (h) => `
          <article class="card">
            <span class="tag">${h.category_name}</span>
            <h3><a href="${rootPrefix}${h.url}">${h.title}</a></h3>
            <p>${h.description}</p>
          </article>`
        )
        .join("");
    }

    catChips.forEach((chip) => {
      if (chip.getAttribute("data-cat-chip") === activeCat) chip.classList.add("active");
      chip.addEventListener("click", () => {
        catChips.forEach((c) => c.classList.remove("active"));
        chip.classList.add("active");
        activeCat = chip.getAttribute("data-cat-chip");
        renderPageSearch();
      });
    });

    pageInput.addEventListener("input", renderPageSearch);
    renderPageSearch();
  }
})();

const state = { entries: [], query: "", category: "all", sort: "az" };
const $ = (id) => document.getElementById(id);
const normalize = (value) => String(value ?? "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");

async function init() {
  $("year").textContent = new Date().getFullYear();
  try {
    const response = await fetch("data/entries.json");
    if (!response.ok) throw new Error("Could not load the knowledge records.");
    state.entries = await response.json();
    populateCategories();
    render();
  } catch (error) {
    $("cards").innerHTML = '<p class="empty-state">The knowledge library could not be loaded. Please refresh the page or check the repository data file.</p>';
    console.error(error);
  }
}
function populateCategories() {
  const categories = [...new Set(state.entries.map(entry => entry.domain))].sort();
  categories.forEach(category => {
    const option = document.createElement("option");
    option.value = category;
    option.textContent = category;
    $("category").append(option);
  });
}
function filteredEntries() {
  const query = normalize(state.query);
  return state.entries.filter(entry => {
    const matchesCategory = state.category === "all" || entry.domain === state.category;
    const searchable = normalize([entry.title, entry.organism, entry.scientificName, entry.domain, entry.mechanism, entry.application, entry.impact, ...(entry.keywords || [])].join(" "));
    return matchesCategory && (!query || searchable.includes(query));
  }).sort((a,b) => state.sort === "az" ? a.title.localeCompare(b.title) : b.title.localeCompare(a.title));
}
function render() {
  const entries = filteredEntries();
  $("result-count").textContent = entries.length + " / " + state.entries.length + " RECORDS";
  $("empty").hidden = entries.length !== 0;
  $("cards").replaceChildren();
  entries.forEach(entry => {
    const article = document.createElement("article");
    article.className = "knowledge-card";
    const top = document.createElement("div"); top.className = "card-top";
    const tag = document.createElement("span"); tag.className = "tag"; tag.textContent = entry.domain;
    const id = document.createElement("span"); id.className = "record-id"; id.textContent = entry.id;
    top.append(tag,id);
    const title = document.createElement("h3"); title.textContent = entry.title;
    const organism = document.createElement("p"); organism.className = "card-organism"; organism.textContent = entry.organism;
    const summary = document.createElement("p"); summary.className = "card-summary"; summary.textContent = entry.summary;
    const button = document.createElement("button"); button.className = "card-open"; button.textContent = "Explore strategy →";
    button.addEventListener("click", () => openDetails(entry));
    article.append(top,title,organism,summary,button);
    $("cards").append(article);
  });
}
function openDetails(entry) {
  $("detail-domain").textContent = entry.domain + " · " + entry.id;
  $("detail-title").textContent = entry.title;
  $("detail-organism").textContent = entry.organism + (entry.scientificName ? " · " + entry.scientificName : "");
  $("detail-strategy").textContent = entry.mechanism;
  $("detail-application").textContent = entry.application;
  $("detail-impact").textContent = entry.impact;
  const sources = $("detail-sources"); sources.replaceChildren();
  (entry.sources || []).forEach(source => {
    const li = document.createElement("li");
    const link = document.createElement("a");
    link.href = source.url; link.target = "_blank"; link.rel = "noreferrer"; link.textContent = source.label;
    li.append(link); sources.append(li);
  });
  $("detail-meta").textContent = "RECORD STATUS: " + (entry.status || "unreviewed") + " · LAST REVIEWED: " + (entry.lastReviewed || "not recorded");
  $("detail-dialog").showModal();
}
$("search").addEventListener("input", event => { state.query = event.target.value; render(); });
$("category").addEventListener("change", event => { state.category = event.target.value; render(); });
$("sort").addEventListener("change", event => { state.sort = event.target.value; render(); });
$("close-dialog").addEventListener("click", () => $("detail-dialog").close());
$("detail-dialog").addEventListener("click", event => { if (event.target === $("detail-dialog")) $("detail-dialog").close(); });
document.addEventListener("keydown", event => {
  if (event.key === "/" && !["INPUT","TEXTAREA","SELECT"].includes(document.activeElement.tagName)) { event.preventDefault(); $("search").focus(); }
});
init();
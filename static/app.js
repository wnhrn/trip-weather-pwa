const UI_TEXT = {
  en: {
    title: "Trip Weather Planner",
    searchPlaceholder: "Enter your destination here...",
    startPlaceholder: "Select start date",
    endPlaceholder: "Select end date",
    analyze: "Check 10-year weather",
    toggle: "中文",
    noCity: "No cities found.",
    missingInput: "Please search for a city and select both dates.",
    avgHigh: "Avg High",
    avgLow: "Avg Low",
    recHigh: "Record High",
    recLow: "Record Low",
    rain: "Rainy Day Chance",
    typical: "Typical",
    days: "Days analyzed",
  },
  zh: {
    title: "旅行历史天气查询",
    searchPlaceholder: "请输入目的地城市...",
    startPlaceholder: "选择出发日期",
    endPlaceholder: "选择返程日期",
    analyze: "查询近10年天气",
    toggle: "EN",
    noCity: "未找到匹配城市。",
    missingInput: "请先搜索城市并选择出发和返程日期。",
    avgHigh: "平均最高温",
    avgLow: "平均最低温",
    recHigh: "历史最高温",
    recLow: "历史最低温",
    rain: "降雨概率",
    typical: "常见天气",
    days: "统计天数",
  },
};

let lang = localStorage.getItem("lang") || (navigator.language.startsWith("zh") ? "zh" : "en");
let cities = [];

function applyLanguage() {
  document.documentElement.lang = lang;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    el.textContent = UI_TEXT[lang][el.dataset.i18n];
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
    el.placeholder = UI_TEXT[lang][el.dataset.i18nPlaceholder];
  });
  document.getElementById("lang-toggle").textContent = UI_TEXT[lang].toggle;
  localStorage.setItem("lang", lang);
}

async function loadDailyBackground() {
  try {
    const res = await fetch(`/api/daily-photo?lang=${lang}`);
    const data = await res.json();
    if (data.url) {
      document.body.style.backgroundImage =
        `linear-gradient(rgba(0, 0, 0, 0.15), rgba(0, 0, 0, 0.25)), url("${data.url}")`;
    }
  } catch {
    // Keep CSS fallback gradient if offline
  }
}

async function handleCitySearch() {
  const q = document.getElementById("city-input").value.trim();
  if (q.length < 2) return;
  const res = await fetch(`/api/cities?q=${encodeURIComponent(q)}&lang=${lang}`);
  const data = await res.json();
  cities = data.results || [];
  const select = document.getElementById("city-select");
  select.innerHTML = cities
    .map((c, i) => `<option value="${i}">${c.name}, ${c.admin1 || ""} (${c.country || ""})</option>`)
    .join("");
  select.hidden = cities.length === 0;
  if (!cities.length) alert(UI_TEXT[lang].noCity);
}

document.getElementById("lang-toggle").addEventListener("click", () => {
  lang = lang === "en" ? "zh" : "en";
  applyLanguage();
});

document.getElementById("search-btn").addEventListener("click", handleCitySearch);
document.getElementById("city-input").addEventListener("keydown", (e) => {
  if (e.key === "Enter") handleCitySearch();
});

document.getElementById("analyze-btn").addEventListener("click", async () => {
  const idx = document.getElementById("city-select").value;
  const startVal = document.getElementById("start-date").value;
  const endVal = document.getElementById("end-date").value;

  if (!cities[idx] || !startVal || !endVal) {
    alert(UI_TEXT[lang].missingInput);
    return;
  }

  const city = cities[idx];
  const [, sm, sd] = startVal.split("-");
  const [, em, ed] = endVal.split("-");

  const url =
    `/api/trip-weather?lat=${city.latitude}&lon=${city.longitude}` +
    `&start_month=${+sm}&start_day=${+sd}&end_month=${+em}&end_day=${+ed}&lang=${lang}`;
  const res = await fetch(url);
  const s = await res.json();
  const t = UI_TEXT[lang];

  const box = document.getElementById("result");
  box.hidden = false;
  box.innerHTML = `
    <h3>${city.name}</h3>
    <p><strong>${t.avgHigh}:</strong> ${s.avg_high_c}°C | <strong>${t.avgLow}:</strong> ${s.avg_low_c}°C</p>
    <p><strong>${t.recHigh}:</strong> ${s.record_high_c}°C | <strong>${t.recLow}:</strong> ${s.record_low_c}°C</p>
    <p><strong>${t.rain}:</strong> ${s.rain_chance_pct}% | <strong>${t.typical}:</strong> ${s.typical_weather}</p>
    <p><small>${t.days}: ${s.days_analyzed}</small></p>
  `;
});

applyLanguage();
loadDailyBackground();

if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("/sw.js");
}
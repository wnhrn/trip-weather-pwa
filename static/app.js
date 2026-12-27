let cities = [];

document.getElementById("search-btn").addEventListener("click", async () => {
  const q = document.getElementById("city-input").value.trim();
  if (q.length < 2) return;
  const res = await fetch(`/api/cities?q=${encodeURIComponent(q)}&lang=en`);
  const data = await res.json();
  cities = data.results || [];
  const select = document.getElementById("city-select");
  select.innerHTML = cities.map((c, i) =>
    `<option value="${i}">${c.name}, ${c.admin1 || ""} (${c.country || ""})</option>`
  ).join("");
  select.hidden = cities.length === 0;
  if (!cities.length) alert("No cities found.");
});

document.getElementById("analyze-btn").addEventListener("click", async () => {
  const idx = document.getElementById("city-select").value;
  if (!cities[idx]) return;
  const city = cities[idx];
  const [, sm, sd] = document.getElementById("start-date").value.split("-");
  const [, em, ed] = document.getElementById("end-date").value.split("-");

  const url = `/api/trip-weather?lat=${city.latitude}&lon=${city.longitude}`
    + `&start_month=${+sm}&start_day=${+sd}&end_month=${+em}&end_day=${+ed}&lang=en`;
  const res = await fetch(url);
  const s = await res.json();

  const box = document.getElementById("result");
  box.hidden = false;
  box.innerHTML = `
    <h3>${city.name}</h3>
    <p><strong>Avg High:</strong> ${s.avg_high_c}°C | <strong>Avg Low:</strong> ${s.avg_low_c}°C</p>
    <p><strong>Record High:</strong> ${s.record_high_c}°C | <strong>Record Low:</strong> ${s.record_low_c}°C</p>
    <p><strong>Rainy Day Chance:</strong> ${s.rain_chance_pct}% | <strong>Typical:</strong> ${s.typical_weather}</p>
    <p><small>Based on ${s.days_analyzed} historical days</small></p>
  `;
});
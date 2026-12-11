// 홈 피드: 펼쳐보기, 키워드 롤링, 필터 (모두 브라우저 안에서만 동작)
(() => {

// 펼쳐보기: 3줄을 넘는 요약에만 버튼을 보여줍니다.
document.querySelectorAll(".post").forEach((post) => {
  const summary = post.querySelector(".summary");
  const button = post.querySelector(".expand");
  if (summary.scrollHeight <= summary.clientHeight + 1) {
    button.hidden = true;
    return;
  }
  button.addEventListener("click", () => {
    const open = summary.classList.toggle("open");
    button.textContent = open ? "접기 ▴" : "펼쳐보기 ▾";
  });
});

// 키워드로 보는 이슈: 4초마다 다음 항목으로
const kwItems = [...document.querySelectorAll(".kw-item")];
const kwIndex = document.getElementById("kw-index");
let kwCurrent = 0;
function showKeyword(i) {
  kwCurrent = (i + kwItems.length) % kwItems.length;
  kwItems.forEach((el, idx) => el.classList.toggle("active", idx === kwCurrent));
  kwIndex.textContent = kwCurrent + 1;
}
if (kwItems.length) {
  document.getElementById("kw-prev").addEventListener("click", () => showKeyword(kwCurrent - 1));
  document.getElementById("kw-next").addEventListener("click", () => showKeyword(kwCurrent + 1));
  setInterval(() => showKeyword(kwCurrent + 1), 4000);
}

// 필터: 관심 코인 / 많이 언급된 코인 / 코인 / 기간
const filters = document.querySelector(".filters");
const coinSelect = document.getElementById("filter-coin");
const periodSelect = document.getElementById("filter-period");
const feed = document.querySelector(".feed");
let chipFilter = null; // "watchlist" | "top" | null

function daysBetween(a, b) {
  return Math.round((new Date(a) - new Date(b)) / 86400000);
}

function applyFilters() {
  const watchlist = filters.dataset.watchlist.split(",");
  const topCoin = filters.dataset.topCoin;
  const coin = coinSelect.value;
  const period = Number(periodSelect.value || 0);
  let visible = 0;

  document.querySelectorAll(".post").forEach((post) => {
    const coins = post.dataset.coins.split(",");
    let show = true;
    if (chipFilter === "watchlist") show = coins.some((c) => watchlist.includes(c));
    if (chipFilter === "top") show = coins.includes(topCoin);
    if (show && coin) show = coins.includes(coin);
    if (show && period) show = daysBetween(feed.dataset.today, post.dataset.day) < period;
    post.hidden = !show;
    if (show) visible += 1;
  });

  document.querySelectorAll(".date-group").forEach((group) => {
    group.hidden = !group.querySelector(".post:not([hidden])");
  });
  feed.querySelector(".empty").hidden = visible > 0;
}

filters.querySelectorAll(".chip-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    chipFilter = chipFilter === btn.dataset.filter ? null : btn.dataset.filter;
    filters.querySelectorAll(".chip-btn").forEach((b) =>
      b.classList.toggle("active", b.dataset.filter === chipFilter));
    applyFilters();
  });
});
coinSelect.addEventListener("change", applyFilters);
periodSelect.addEventListener("change", applyFilters);
})();

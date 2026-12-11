// 글쓰기: POST /api/posts 로 저장하고 상세 화면으로 이동
(() => {
const form = document.getElementById("post-form");
const errorBox = document.getElementById("post-error");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorBox.hidden = true;
  const data = Object.fromEntries(new FormData(form));
  try {
    const res = await fetch("/api/posts", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });
    const body = await res.json();
    if (!res.ok) throw new Error(body.message || `저장 실패 (${res.status})`);
    location.href = `/posts/${body.id}`;
  } catch (err) {
    errorBox.textContent = err.message;
    errorBox.hidden = false;
  }
});

// "AI로 점검" (과제 10. 통합 시나리오): Day 5에 /api/agent/run 연결 예정
document.getElementById("ai-check-btn").addEventListener("click", () => {
  const result = document.getElementById("ai-check-result");
  result.textContent = "(예시) Day 5에 연결됩니다. 비슷한 글 검색, 인용한 시세 확인, 제목·태그 추천을 보여줄 예정이에요.";
  result.hidden = false;
});
})();

// 게시글 상세: 호재/악재 반응, 댓글 작성, 공유, AI 분석 스텁
(() => {
const detail = document.querySelector(".detail");
const postId = detail.dataset.postId;

async function postJson(url, data) {
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  const body = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(body.message || `요청 실패 (${res.status})`);
  return body;
}

// 반응: POST /api/posts/<id>/reactions
document.querySelectorAll(".react-btn").forEach((btn) => {
  btn.addEventListener("click", async () => {
    try {
      const reactions = await postJson(`/api/posts/${postId}/reactions`, { type: btn.dataset.type });
      document.querySelectorAll(".react-btn").forEach((b) => {
        b.querySelector("b").textContent = reactions[b.dataset.type];
      });
      btn.classList.add("pressed");
    } catch (err) {
      alertInline(err.message);
    }
  });
});

// 댓글: POST /api/posts/<id>/comments
const form = document.getElementById("comment-form");
const errorBox = document.getElementById("comment-error");
function alertInline(message) {
  errorBox.textContent = message;
  errorBox.hidden = false;
}
form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorBox.hidden = true;
  const data = Object.fromEntries(new FormData(form));
  try {
    await postJson(`/api/posts/${postId}/comments`, data);
    location.hash = "comments";
    location.reload();
  } catch (err) {
    alertInline(err.message);
  }
});

// 공유: 주소 복사
document.getElementById("share-btn").addEventListener("click", async (event) => {
  try {
    await navigator.clipboard.writeText(location.href.split("#")[0]);
    event.target.textContent = "주소 복사됨";
  } catch {
    event.target.textContent = "복사 실패";
  }
});

// AI 분석: Day 5에 /api/agent/run (summarize_thread) 연결 예정
document.getElementById("ai-btn").addEventListener("click", () => {
  const result = document.getElementById("ai-result");
  result.textContent = "(예시) 아직 AI 분석이 연결되지 않았어요. Day 5에 summarize_thread tool로 연결됩니다.";
  result.hidden = false;
});
})();

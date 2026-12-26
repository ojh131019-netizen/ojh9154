const API_BASE = "http://127.0.0.1:8000"; // 에이피아이 베이스 : 백엔드 서버 주소

const taskInput = document.querySelector("#task-input");
const addBtn = document.querySelector("#add-btn");
const deleteLastBtn = document.querySelector("#delete-last-btn");
const taskTbody = document.querySelector("#task-tbody");

// DB에서 전체 목록을 가져와 테이블을 다시 그리는 함수
async function loadTasks() {
  const response = await fetch(`${API_BASE}/tasks`); // 어웨이트 페치
  const tasks = await response.json(); // 어웨이트 리스폰스.제이슨()

  taskTbody.innerHTML = "";

  for (const task of tasks) {
    const tr = document.createElement("tr");

    const tdId = document.createElement("td");
    tdId.textContent = task.id;

    const tdTitle = document.createElement("td");
    tdTitle.textContent = task.title;

    const tdDone = document.createElement("td");
    tdDone.textContent = task.done;

    tr.appendChild(tdId);
    tr.appendChild(tdTitle);
    tr.appendChild(tdDone);
    taskTbody.appendChild(tr);
  }
}

// [추가] 버튼 클릭: POST 요청으로 study.db에 저장
addBtn.addEventListener("click", async function () {
  const title = taskInput.value.trim();

  if (!title) {
    alert("할 일을 먼저 입력해 주세요!");
    return;
  }

  await fetch(`${API_BASE}/tasks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title: title }) // 제이슨.스트링기파이
  });

  taskInput.value = "";
  await loadTasks();
});

// [마지막 항목 삭제] 버튼 클릭: DELETE 요청으로 study.db에서 마지막 항목 삭제
deleteLastBtn.addEventListener("click", async function () {
  const response = await fetch(`${API_BASE}/tasks/last`, {
    method: "DELETE"
  });
  const result = await response.json();

  if (!result.ok) {
    alert("삭제할 데이터가 없습니다!");
    return;
  }

  await loadTasks();
});

// 화면을 처음 열 때 DB에 저장된 목록 불러오기
loadTasks();
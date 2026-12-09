// Lát nữa Hiếu chốt port và key thì bạn chỉ cần sửa 2 dòng này
const API_URL = "http://localhost:8000/students";
const API_KEY = "secret-api-key-123";

const tableBody = document.getElementById("studentTableBody");
const statusMsg = document.getElementById("statusMsg");
const studentForm = document.getElementById("studentForm");
const btnLoad = document.getElementById("btnLoad");

// 1. Gọi GET để tải danh sách sinh viên
async function loadStudents() {
  statusMsg.textContent = "Đang gọi API...";
  try {
    const res = await fetch(API_URL);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();

    renderTable(data);
    statusMsg.textContent = `Tải thành công (${data.length} sinh viên)`;
  } catch (err) {
    statusMsg.textContent = "Chưa kết nối được API (kiểm tra server hoặc CORS).";
    console.error(err);
  }
}

function createRowHtml(s) {
  return `
    <tr data-id="${s.id}">
      <td>${s.id}</td>
      <td>${s.name}</td>
      <td>${s.email}</td>
      <td>${s.class_name}</td>
      <td>${s.gpa}</td>
      <td><button class="btn-danger" onclick="deleteStudent(${s.id})">Xóa</button></td>
    </tr>
  `;
}

// Đổ dữ liệu JSON vào bảng HTML
function renderTable(students) {
  if (students.length === 0) {
    tableBody.innerHTML = `<tr id="emptyRow"><td colspan="6" style="text-align:center;">Chưa có dữ liệu</td></tr>`;
    return;
  }

  tableBody.innerHTML = students.map(createRowHtml).join("");
}

// 2. Gọi POST để thêm sinh viên mới
studentForm.addEventListener("submit", async (e) => {
  e.preventDefault();

  const newStudent = {
    name: document.getElementById("name").value.trim(),
    email: document.getElementById("email").value.trim(),
    class_name: document.getElementById("class_name").value.trim(),
    gpa: parseFloat(document.getElementById("gpa").value)
  };

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-API-Key": API_KEY
      },
      body: JSON.stringify(newStudent)
    });

    if (!res.ok) {
      const errData = await res.json().catch(() => ({}));
      alert("Thêm thất bại: " + (errData.message || errData.detail || `Lỗi ${res.status}`));
      return;
    }

    const created = await res.json();
    const emptyRow = document.getElementById("emptyRow");
    if (emptyRow) emptyRow.remove();
    tableBody.insertAdjacentHTML("beforeend", createRowHtml(created));

    studentForm.reset();
    statusMsg.textContent = `Đã thêm sinh viên #${created.id}`;
  } catch (err) {
    alert("Không thể kết nối tới server API.");
    console.error(err);
  }
});

// 3. Gọi DELETE để xóa sinh viên
async function deleteStudent(id) {
  if (!confirm(`Bạn có chắc muốn xóa sinh viên ID ${id}?`)) return;

  try {
    const res = await fetch(`${API_URL}/${id}`, {
      method: "DELETE",
      headers: { "X-API-Key": API_KEY }
    });

    if (!res.ok) {
      alert(`Xóa thất bại (Mã lỗi ${res.status})`);
      return;
    }
    const row = tableBody.querySelector(`tr[data-id="${id}"]`);
    if (row) row.remove();
    if (tableBody.children.length === 0) renderTable([]);
    statusMsg.textContent = `Đã xóa sinh viên #${id}`;
  } catch (err) {
    alert("Không thể kết nối tới server API.");
    console.error(err);
  }
}

btnLoad.addEventListener("click", loadStudents);
loadStudents();


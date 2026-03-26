let currentEditId = null;

// FIXED COLUMN ORDER 
const COLUMNS = [
  "id",
  "student_name",
  "usn",
  "branch",
  "year",
  "section",
  "phone",
  "address",
];

// ---------------- LOADING UI ----------------
function showLoading(el) {
  if (!el) return;
  el.innerHTML = `<div style="padding:10px;">⏳ Loading...</div>`;
}

// ---------------- LOAD DATA ----------------
async function loadStudents() {
  const thead = document.querySelector("#table thead");
  const tbody = document.querySelector("#table tbody");

  if (!thead || !tbody) return;

  showLoading(tbody);

  try {
    const res = await fetch("/students");
    const data = await res.json();

    thead.innerHTML = "";
    tbody.innerHTML = "";

    if (!data || data.length === 0) {
      tbody.innerHTML = "<tr><td colspan='9'>No records found</td></tr>";
      return;
    }

    // ✅ FIXED: use predefined column order
    let headerRow = "<tr>";
    COLUMNS.forEach((col) => {
      headerRow += `<th>${col}</th>`;
    });
    headerRow += "<th>Actions</th></tr>";
    thead.innerHTML = headerRow;

    data.forEach((row) => {
      let tr = "<tr>";

      COLUMNS.forEach((col) => {
        tr += `<td>${row[col] ?? ""}</td>`;
      });

      tr += `
        <td>
          <button class="edit-btn" onclick='openEdit(${JSON.stringify(row)})'>Edit</button>
          <button class="delete-btn" onclick="deleteStudent(${row.id})">Delete</button>
        </td>
      `;

      tr += "</tr>";
      tbody.innerHTML += tr;
    });
  } catch (err) {
    console.error(err);
    tbody.innerHTML = "<tr><td colspan='9'>Error loading data</td></tr>";
  }
}

// ---------------- ADD ----------------
async function add() {
  const data = {
    student_name: document.getElementById("name").value.trim(),
    usn: document.getElementById("usn").value.trim(),
    branch: document.getElementById("branch").value.trim(),
    year: document.getElementById("year").value.trim(),
    section: document.getElementById("section").value.trim(),
    phone: document.getElementById("phone").value.trim(),
    address: document.getElementById("address").value.trim(),
  };

  if (!data.student_name || !data.usn) {
    alert("Name and USN are required");
    return;
  }

  try {
    const res = await fetch("/add", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });

    const result = await res.json();

    if (result.error) {
      alert("Error adding student: " + result.error);
      return;
    }

    clearForm();
    loadStudents();
    alert("✅ Student added successfully!");
  } catch (err) {
    alert("Error adding student");
  }
}

// ---------------- DELETE ----------------
async function deleteStudent(id) {
  if (!confirm("Are you sure you want to delete this record?")) return;

  try {
    const res = await fetch(`/delete/${id}`, {
      method: "DELETE",
    });

    const result = await res.json();

    if (result.error) {
      alert("Delete failed: " + result.error);
      return;
    }

    loadStudents();
    alert("🗑️ Student deleted successfully!");
  } catch (err) {
    alert("Delete failed");
  }
}

// ---------------- OPEN EDIT ----------------
function openEdit(student) {
  if (!student) return;

  currentEditId = student.id;

  document.getElementById("edit_name").value = student.student_name || "";
  document.getElementById("edit_usn").value = student.usn || "";
  document.getElementById("edit_branch").value = student.branch || "";
  document.getElementById("edit_year").value = student.year || "";
  document.getElementById("edit_section").value = student.section || "";
  document.getElementById("edit_phone").value = student.phone || "";
  document.getElementById("edit_address").value = student.address || "";

  document.getElementById("editModal").style.display = "block";
}

// ---------------- CLOSE MODAL ----------------
function closeModal() {
  document.getElementById("editModal").style.display = "none";
}

// ---------------- UPDATE ----------------
async function updateStudent() {
  const data = {
    student_name: document.getElementById("edit_name").value.trim(),
    usn: document.getElementById("edit_usn").value.trim(),
    branch: document.getElementById("edit_branch").value.trim(),
    year: document.getElementById("edit_year").value.trim(),
    section: document.getElementById("edit_section").value.trim(),
    phone: document.getElementById("edit_phone").value.trim(),
    address: document.getElementById("edit_address").value.trim(),
  };

  if (!data.student_name || !data.usn) {
    alert("Name and USN are required");
    return;
  }

  try {
    const res = await fetch(`/update/${currentEditId}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });

    const result = await res.json();

    if (result.error) {
      alert("Update failed: " + result.error);
      return;
    }

    closeModal();
    loadStudents();
    alert("✏️ Student updated successfully!");
  } catch (err) {
    alert("Update error");
  }
}

// ---------------- CLEAR FORM ----------------
function clearForm() {
  document.getElementById("name").value = "";
  document.getElementById("usn").value = "";
  document.getElementById("branch").value = "";
  document.getElementById("year").value = "";
  document.getElementById("section").value = "";
  document.getElementById("phone").value = "";
  document.getElementById("address").value = "";
}

// ---------------- INIT ----------------
document.addEventListener("DOMContentLoaded", () => {
  if (document.querySelector("#table")) {
    loadStudents();
  }
});

// ---------------- NLQ ----------------
async function ask() {
  const q = document.getElementById("q").value;
  const resultDiv = document.getElementById("result");

  if (!resultDiv) return;

  showLoading(resultDiv);

  try {
    const res = await fetch("/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question: q }),
    });

    const data = await res.json();

    if (data.error) {
      resultDiv.innerHTML = `<span style="color:red;">${data.error}</span>`;
      return;
    }

    if (!data.result || data.result.length === 0) {
      resultDiv.innerHTML = "No results found";
      return;
    }

    // ---------------- HANDLE AGGREGATES ----------------
    const firstRow = data.result[0];
    const keys = Object.keys(firstRow);

    if (keys.length === 1) {
      // e.g., COUNT(*) AS total
      resultDiv.innerHTML = `<div>Total: ${firstRow[keys[0]]}</div>`;
      return;
    }

    // ---------------- NORMAL TABLE ----------------
    let table = "<table><thead><tr>";

    COLUMNS.forEach((col) => {
      table += `<th>${col}</th>`;
    });

    table += "</tr></thead><tbody>";

    data.result.forEach((row) => {
      table += "<tr>";
      COLUMNS.forEach((col) => {
        table += `<td>${row[col] ?? ""}</td>`;
      });
      table += "</tr>";
    });

    table += "</tbody></table>";
    resultDiv.innerHTML = table;
  } catch (err) {
    resultDiv.innerHTML = "Error processing query";
  }
}

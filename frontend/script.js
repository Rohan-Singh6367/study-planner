const API = "http://127.0.0.1:5000";

// SIGNUP
function signup() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    fetch("http://127.0.0.1:5000/signup", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({username, password})
    })
    .then(res => res.json())
    .then(data => {
        alert(data.message);
    });
}
// LOGIN
function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    fetch("http://127.0.0.1:5000/login", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({username, password})
    })
    .then(res => res.json())
    .then(data => {
        if (data.message === "Login success") {
            alert("Login successful ✅");
        } else {
            alert("Login failed ❌");
        }
    });
}
// ADD TASK
function addTask() {
    const task = document.getElementById("task").value;
    const hours = document.getElementById("hours").value;

    fetch(API + "/add", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({task, hours})
    })
    .then(res => res.json())
    .then(data => alert(data.message));
}

// GET TASKS
function getTasks() {
    fetch(API + "/tasks")
    .then(res => res.json())
    .then(data => {
        const list = document.getElementById("taskList");
        list.innerHTML = "";

        data.forEach(t => {
            const li = document.createElement("li");
            li.textContent = `${t[1]} - ${t[2]} hrs`;
            list.appendChild(li);
        });
    });
}

// AI SCHEDULE
function getAdvice() {
    fetch(API + "/recommend")
    .then(res => res.json())
    .then(data => {
        const box = document.getElementById("advice");
        box.innerHTML = "<h3>📅 Schedule:</h3>";

        data.schedule.forEach(s => {
            box.innerHTML += `<p>${s}</p>`;
        });
    });
}

// PROGRESS
function getProgress() {
    fetch(API + "/progress")
    .then(res => res.json())
    .then(data => {
        alert("Total Study Hours: " + data.total_hours);
    });
}
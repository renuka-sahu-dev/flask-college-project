// ======================
// REGISTER SUCCESS
// ======================

function registerSuccess() {
    alert("Registration Successful!");
}


// ======================
// LOGIN SUCCESS
// ======================

function loginSuccess() {

    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    if(email == "" || password == "") {
        alert("Please fill all fields");
    }
    else {
        alert("Login Successful");
        window.location.href = "/dashboard";
    }
}


// ======================
// APPLY JOB
// ======================

function applyJob() {
    alert("Job Applied Successfully!");
}


// ======================
// DARK MODE
// ======================

function darkMode() {

    document.body.classList.toggle("dark");

}


// ======================
// SEARCH JOB
// ======================

function searchJob() {

    let input = document.getElementById("search").value.toLowerCase();

    let jobs = document.querySelectorAll(".job");

    jobs.forEach(job => {

        let text = job.innerText.toLowerCase();

        if(text.includes(input)) {
            job.style.display = "block";
        }
        else {
            job.style.display = "none";
        }

    });

}


// ======================
// DELETE JOB
// ======================

function deleteJob() {

    let confirmDelete = confirm("Are you sure?");

    if(confirmDelete) {
        alert("Job Deleted");
    }

}


// ======================
// LOGOUT
// ======================

function logout() {

    alert("Logged Out");

    window.location.href = "/";

}

// Get form element
const studentForm = document.getElementById("studentForm");

// Listen for form submission
studentForm.addEventListener("submit", function(event) {

    // Stop automatic form submission
    event.preventDefault();

    // Get student information
    const name = document.getElementById("studentName").value.trim();

    const email = document.getElementById("studentEmail").value.trim();

    const phone = document.getElementById("studentPhone").value.trim();

    const course = document.getElementById("studentCourse").value;

    const gender = document.getElementById("studentGender").value;

    const message = document.getElementById("message");

    // Check empty fields
    if (name === "" || email === "" || phone === "" ||
        course === "" || gender === "") {

        message.innerText = "Please fill all fields!";
        message.style.color = "red";
        return;
    }

    // Check phone number
    if (!/^[0-9]{10}$/.test(phone)) {

        message.innerText = "Enter a valid 10 digit phone number!";
        message.style.color = "red";
        return;
    }

    // Check email format
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {

        message.innerText = "Please enter a valid email!";
        message.style.color = "red";
        return;
    }

    // Display success message
    message.innerText = "Student registered successfully!";
    message.style.color = "green";

    console.log("Student Name:", name);
    console.log("Email:", email);
    console.log("Phone:", phone);
    console.log("Course:", course);
    console.log("Gender:", gender);

});


// Student search functionality

const searchInput = document.getElementById("searchInput");

if (searchInput) {

    searchInput.addEventListener("input", function() {

        const searchValue = searchInput.value.toLowerCase();

        const rows = document.querySelectorAll("#studentTable tr");

        rows.forEach(function(row) {

            const studentData = row.innerText.toLowerCase();

            if (studentData.includes(searchValue)) {
                row.style.display = "";
            } else {
                row.style.display = "none";
            }

        });

    });

}


// Student Management System JavaScript

console.log("Student Management System Loaded Successfully!");

const resumeFile = document.getElementById("resumeFile");
const dropArea = document.getElementById("dropArea");
const fileName = document.getElementById("fileName");

const jobDescription = document.getElementById("jobDescription");
const charCount = document.getElementById("charCount");

const analyzeBtn = document.getElementById("analyzeBtn");
const btnText = document.getElementById("btnText");
const loader = document.getElementById("loader");

const errorMessage = document.getElementById("errorMessage");
const results = document.getElementById("results");

// ==================================================
// File Selection
// ==================================================

resumeFile.addEventListener("change", function () {


if (resumeFile.files.length > 0) {

    const file = resumeFile.files[0];

    validateFile(file);
}

});

// ==================================================
// File Validation
// ==================================================

function validateFile(file) {

 
const allowedExtensions = [
    "pdf",
    "docx"
];

const extension =
    file.name.split(".").pop().toLowerCase();


if (!allowedExtensions.includes(extension)) {

    errorMessage.textContent =
        "Please upload a PDF or DOCX file.";

    resumeFile.value = "";

    fileName.textContent =
        "No file selected";

    return false;
}


// Check file size
// Maximum 5 MB

const maxSize = 5 * 1024 * 1024;

if (file.size > maxSize) {

    errorMessage.textContent =
        "File size must be less than 5 MB.";

    resumeFile.value = "";

    fileName.textContent =
        "No file selected";

    return false;
}


fileName.textContent =
    "Selected: " + file.name;

errorMessage.textContent = "";

return true;
 

}

// ==================================================
// Drag Over
// ==================================================

dropArea.addEventListener(
"dragover",
function (event) {

 
    event.preventDefault();

    dropArea.classList.add("dragover");

}
 

);

// ==================================================
// Drag Leave
// ==================================================

dropArea.addEventListener(
"dragleave",
function () {
 
    dropArea.classList.remove("dragover");

}
 

);

// ==================================================
// Drop File
// ==================================================

dropArea.addEventListener(
"drop",
function (event) {

 
    event.preventDefault();

    dropArea.classList.remove("dragover");


    const files = event.dataTransfer.files;


    if (files.length > 0) {

        const file = files[0];


        if (validateFile(file)) {

            const dataTransfer =
                new DataTransfer();

            dataTransfer.items.add(file);

            resumeFile.files =
                dataTransfer.files;

        }

    }

}
 

);

// ==================================================
// Character Counter
// ==================================================

jobDescription.addEventListener(
"input",
function () {


    charCount.textContent =
        jobDescription.value.length;

}


);

// ==================================================
// Analyze Resume
// ==================================================

analyzeBtn.addEventListener(
"click",
async function () {


    // Clear previous error

    errorMessage.textContent = "";


    // ------------------------------------------
    // Validate Resume
    // ------------------------------------------

    if (resumeFile.files.length === 0) {

        errorMessage.textContent =
            "Please upload your resume.";

        return;
    }


    // ------------------------------------------
    // Validate Job Description
    // ------------------------------------------

    if (jobDescription.value.trim() === "") {

        errorMessage.textContent =
            "Please enter the job description.";

        return;
    }


    // ------------------------------------------
    // Validate File Again
    // ------------------------------------------

    if (!validateFile(resumeFile.files[0])) {

        return;
    }


    // ------------------------------------------
    // Loading State
    // ------------------------------------------

    analyzeBtn.disabled = true;

    btnText.textContent =
        "Analyzing...";

    loader.classList.remove("hidden");


    // ------------------------------------------
    // Create Form Data
    // ------------------------------------------

    const formData = new FormData();


    formData.append(
        "resume",
        resumeFile.files[0]
    );


    formData.append(
        "job_description",
        jobDescription.value.trim()
    );


    try {


        // --------------------------------------
        // Send Request to Flask
        // --------------------------------------

        const response = await fetch(
            "/analyze",
            {
                method: "POST",
                body: formData
            }
        );


        // --------------------------------------
        // Get Response Data
        // --------------------------------------

        const data =
            await response.json();


        // --------------------------------------
        // Check Flask Error
        // --------------------------------------

        if (!response.ok) {

            throw new Error(
                data.error ||
                "Resume analysis failed."
            );
        }


        // --------------------------------------
        // Display Results
        // --------------------------------------

        displayResults(data);


    } catch (error) {


        console.error(
            "Analysis Error:",
            error
        );


        errorMessage.textContent =
            error.message ||
            "Unable to analyze resume. Please try again.";

    }


    // ------------------------------------------
    // Reset Loading State
    // ------------------------------------------

    analyzeBtn.disabled = false;

    btnText.textContent =
        "Analyze Resume";

    loader.classList.add("hidden");

}


);

// ==================================================
// Display Results
// ==================================================

function displayResults(data) {

 
// ------------------------------------------
// ATS Score
// ------------------------------------------

document.getElementById("score")
    .textContent =
    data.score ?? 0;


// ------------------------------------------
// Matched Skills
// ------------------------------------------

displaySkills(
    "matchedSkills",
    data.matched_skills || [],
    "matched"
);


// ------------------------------------------
// Missing Skills
// ------------------------------------------

displaySkills(
    "missingSkills",
    data.missing_skills || [],
    "missing"
);


// ------------------------------------------
// Recommendations
// ------------------------------------------

displayRecommendations(
    data.recommendations || []
);


// ------------------------------------------
// Show Results
// ------------------------------------------

results.classList.remove("hidden");


// ------------------------------------------
// Scroll to Results
// ------------------------------------------

results.scrollIntoView({
    behavior: "smooth",
    block: "start"
});


}

// ==================================================
// Display Skills
// ==================================================

function displaySkills(
elementId,
skills,
className
) {


const container =
    document.getElementById(elementId);


// Clear previous results

container.innerHTML = "";


// No skills

if (skills.length === 0) {

    container.innerHTML =
        "<p>No skills found.</p>";

    return;
}


// Add each skill

skills.forEach(
    function (skill) {


        const span =
            document.createElement("span");


        span.className =
            "skill " + className;


        span.textContent =
            skill;


        container.appendChild(span);

    }
);
 

}

// ==================================================
// Display Recommendations
// ==================================================

function displayRecommendations(
recommendations
) {

 
const list =
    document.getElementById(
        "recommendations"
    );


// Clear previous recommendations

list.innerHTML = "";


// No recommendations

if (recommendations.length === 0) {

    const li =
        document.createElement("li");

    li.textContent =
        "No recommendations available.";

    list.appendChild(li);

    return;
}


// Add recommendations

recommendations.forEach(
    function (recommendation) {


        const li =
            document.createElement("li");


        li.textContent =
            recommendation;


        list.appendChild(li);

    }
);
 

}

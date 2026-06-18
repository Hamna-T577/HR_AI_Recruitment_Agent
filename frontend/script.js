async function uploadFiles() {

    const files =
        document.getElementById(
            "resumeFiles"
        ).files;

    const formData =
        new FormData();

    for(let i=0;i<files.length;i++){

        formData.append(
            "files",
            files[i]
        );
    }

    const response =
        await fetch(
            "http://127.0.0.1:8000/upload-resumes",
            {
                method:"POST",
                body:formData
            }
        );

    const result =
        await response.json();

    alert(
        JSON.stringify(result)
    );
}

async function analyzeCandidates() {

    console.log("Analyze button clicked");

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/analyze",
            {
                method: "POST"
            }
        );

        console.log(response);

        const candidates = await response.json();

        console.log(candidates);

        let html = `
        <table border="1">

        <tr>
            <th>Select</th>
            <th>Name</th>
            <th>Email</th>
            <th>Score</th>
            <th>Summary</th>
        </tr>
        `;

        candidates.forEach(candidate => {

            html += `
            <tr>

            <td>
            <input
            type="checkbox"
            value="${candidate.email}">
            </td>

            <td>${candidate.name}</td>

            <td>${candidate.email}</td>

            <td>${candidate.score}</td>

            <td>${candidate.summary}</td>

            </tr>
            `;
        });

        html += "</table>";

        document.getElementById("results").innerHTML = html;

    }

    catch(error){

        console.log(error);

        alert("Error occurred. Check F12 console.");
    }

}
async function scheduleInterview(){

    const selectedEmails = [];

    document
    .querySelectorAll(
        'input[type="checkbox"]:checked'
    )
    .forEach(cb => {

        selectedEmails.push(
            cb.value
        );

    });

    if(selectedEmails.length === 0){

        alert(
            "Select at least one candidate"
        );

        return;
    }

    const response =
        await fetch(
            "http://127.0.0.1:8000/schedule",
            {
                method:"POST",

                headers:{
                    "Content-Type":
                    "application/json"
                },

                body:JSON.stringify({

                    emails:selectedEmails

                })
            }
        );

    const result =
        await response.json();

    alert(
        result.message
    );
}


async function uploadJD() {

    const file =
        document.getElementById("jdFile").files[0];

    if (!file) {

        alert("Please select a Job Description file.");

        return;
    }

    const formData = new FormData();

    formData.append(
        "file",
        file
    );

    const response = await fetch(
        "http://127.0.0.1:8000/upload-jd",
        {
            method: "POST",
            body: formData
        }
    );

    const data = await response.json();

    alert(data.message);
}
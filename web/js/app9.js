console.log("App9 Loaded");

// ------------------------

const imageUpload =
document.getElementById(
    "imageUpload"
);

const uploadBtn =
document.getElementById(
    "uploadBtn"
);

const preview =
document.getElementById(
    "preview"
);

const statusText =
document.getElementById(
    "status"
);

// ------------------------
// PREVIEW
// ------------------------

imageUpload.addEventListener(
"change",
(event)=>{

    const file =
    event.target.files[0];

    if(!file)
    return;

    console.log(
        "Selected:",
        file.name
    );

    preview.src =
    URL.createObjectURL(
        file
    );

}
);

// ------------------------
// UPLOAD
// ------------------------

uploadBtn.addEventListener(
"click",
async ()=>{

    const file =
    imageUpload.files[0];

    if(!file){

        alert(
            "Choose a map first"
        );

        return;

    }

    statusText.innerText =
    "Uploading...";

    const formData =
    new FormData();

    formData.append(
        "image",
        file
    );

    try{

        const response =
        await fetch(

            "http://localhost:5000/process",

            {

                method:"POST",

                body:formData

            }

        );

        const result =
        await response.json();

        console.log(
            result
        );

        if(result.success){

    statusText.innerText =

        "OCR Complete: " +

        result.cleaned;

}
        else{

            statusText.innerText =
            result.message;

        }

    }
    catch(error){

        console.error(
            error
        );

        statusText.innerText =
        "Backend Not Running";

    }

});
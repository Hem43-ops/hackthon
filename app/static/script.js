async function generate(){
    const text = document.getElementById("input").ariaValueMax;


    const res =await fetch("http://localhost:5000/api/generate",
        {
            method:"POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify({text})
        }
    );

    const data = await res.json();
    document.getElementById("output").innerText = JSON.stringify(data,null,2);
}
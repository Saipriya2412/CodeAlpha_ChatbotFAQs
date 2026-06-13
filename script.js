async function sendMessage() {

    let message =
    document.getElementById("message").value;

    if(message.trim() === ""){
        return;
    }

    let response =
    await fetch("/chat",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            message:message
        })
    });

    let data = await response.json();

    let chat =
    document.getElementById("response");

    chat.innerHTML += `
        <div class="message user">
            ${message}
        </div>

        <div class="message bot">
            🤖 ${data.response}
        </div>
    `;

    chat.scrollTop = chat.scrollHeight;

    document.getElementById("message").value="";
}

document.getElementById("message")
.addEventListener("keypress", function(event){

    if(event.key==="Enter"){
        sendMessage();
    }

});
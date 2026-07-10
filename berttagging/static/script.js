let iteration=1;

document.getElementById("getTextButton").addEventListener("click", async() => {
    const wordout = document.getElementById("displayText")
   try{ const wordsin =document.getElementById("insertText");
    
    const readwordsin= wordsin.value;
    const data = { text: readwordsin };
    
    const response = await fetch("/postmethod", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)   // convert JS object to JSON string
    
    
    
    });
    const result = await response.json(); // or response.json() if server returns JSON
    wordout.value = result.word;         
    console.log(result.word)
    wordsin.value = "";
    

} catch(error) {
    console.error("error:" , error);
    
    wordout.value="Failure to function" + iteration;
}
iteration+=1;
})

   
const loading = document.getElementById("loading")
const form = document.querySelector("form")

form.addEventListener("submit",function(){
    console.log("Hii")
    loading.style.display = "flex";
})
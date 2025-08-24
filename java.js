let navbar = document.querySelector('.navbar');
document.querySelector('#menu-btn').onclick = () => {
    navbar.classList.toggle('active');
    
}
let searchForm = document.querySelector('.search-forms');
document.querySelector('#search-btn').onclick = () =>{
    searchForm.classList.toggle('active');
}


function orderConfirmation(item) {
    alert(item + " has been ordered successfully!");
}
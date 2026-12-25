document.addEventListener('DOMContentLoaded',()=>{
 const popup=document.getElementById('happyPopup');
 // Login page sets a one-time flag; this popup is rendered on the protected dashboard.
 if(popup && sessionStorage.getItem('dtsLoginSuccess')==='yes'){
   sessionStorage.removeItem('dtsLoginSuccess'); popup.classList.add('show');
 }
 const loginForm=document.getElementById('loginForm');
 if(loginForm) loginForm.addEventListener('submit',()=>sessionStorage.setItem('dtsLoginSuccess','yes'));
 const cont=document.getElementById('popupContinue');
 if(cont) cont.addEventListener('click',()=>popup.classList.remove('show'));
});

function toggleMenu(){document.getElementById('mobileMenu').classList.toggle('open');}
document.addEventListener('DOMContentLoaded',function(){
  document.querySelectorAll('.alert').forEach(function(a){
    setTimeout(function(){a.style.opacity='0';a.style.transition='.4s';setTimeout(function(){a.remove()},400);},4000);
  });
});

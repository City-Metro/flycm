(()=>{const $=i=>document.getElementById(i);
function menu(o){$('nav').hidden=!o;document.body.classList.toggle('open',o);$('open').setAttribute('aria-expanded',o);$(o?'close':'open').focus()}
$('open').onclick=()=>menu(true);$('close').onclick=()=>menu(false);addEventListener('keydown',e=>e.key=='Escape'&&!$('nav').hidden&&menu(false));
})();

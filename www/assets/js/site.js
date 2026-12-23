// Menu mobile, en-tête au défilement et formulaire de contact.
(function () {
  var racine = document.documentElement;
  var entete = document.querySelector('.entete');
  var burger = document.querySelector('.burger');

  function defile() { entete.classList.toggle('pleine', window.scrollY > 60); }
  window.addEventListener('scroll', defile, { passive: true });
  defile();

  function menu(ouvert) {
    racine.classList.toggle('menu-ouvert', ouvert);
    burger.setAttribute('aria-expanded', ouvert);
    burger.textContent = ouvert ? 'Fermer' : 'Menu';
  }
  burger.addEventListener('click', function () { menu(!racine.classList.contains('menu-ouvert')); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && racine.classList.contains('menu-ouvert')) { menu(false); burger.focus(); }
  });

  // Le site est statique : le message s'ouvre dans WhatsApp ou dans la messagerie de la cliente.
  var form = document.querySelector('.formulaire');
  if (!form) return;
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = function (n) { return form.elements[n].value.trim(); };
    var texte = 'Bonjour, je suis ' + v('nom') + '.\nPrestation : ' + v('soin') + '\n\n' + v('message');
    if (e.submitter && e.submitter.value === 'email') {
      location.href = 'mailto:contactkenzibeaute@gmail.com?subject=' +
        encodeURIComponent('Demande depuis le site : ' + v('soin')) + '&body=' + encodeURIComponent(texte);
    } else {
      window.open('https://wa.me/33627281478?text=' + encodeURIComponent(texte), '_blank', 'noopener');
    }
  });
})();

/* Shared nav behaviour: the What I Build dropdown and the phone menu. */
(function () {
  'use strict';

  document.querySelectorAll('.nav-drop').forEach(function (drop) {
    var btn = drop.querySelector('button');
    function set(open) { drop.classList.toggle('open', open); btn.setAttribute('aria-expanded', open); }
    btn.addEventListener('click', function (e) { e.stopPropagation(); set(!drop.classList.contains('open')); });
    drop.addEventListener('mouseenter', function () { if (matchMedia('(hover:hover)').matches) set(true); });
    drop.addEventListener('mouseleave', function () { set(false); });
  });
  document.addEventListener('click', function () {
    document.querySelectorAll('.nav-drop.open').forEach(function (d) { d.classList.remove('open'); });
  });

  var nav = document.getElementById('navbar');
  var burger = nav && nav.querySelector('.nav-burger');
  if (!burger) return;
  function setMenu(open) {
    nav.classList.toggle('nav-open', open);
    burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  }
  burger.addEventListener('click', function (e) { e.stopPropagation(); setMenu(!nav.classList.contains('nav-open')); });
  nav.querySelectorAll('.nav-panel a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
  document.addEventListener('click', function (e) { if (!nav.contains(e.target)) setMenu(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
})();

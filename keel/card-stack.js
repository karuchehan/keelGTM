/*
 * Keeps see-through stacked cards tidy.
 *
 * The problem cards and the "How I work" cards slide up over one another.
 * Now that they are translucent, a covered card would show through the card
 * on top of it. This trims each card to the part that is still visible: above
 * the next card (with a small gap) and inside its own frame. The trimmed edge
 * gets rounded corners, and the card's border layer (::after, sized by --cut)
 * follows it, so every visible card edge looks like the top edge.
 *
 * It only reads where the cards are on screen. It does not touch the existing
 * scroll animations.
 */
(function () {
  'use strict';

  var SPILL = 80;    // room left above the card so its shadow is not trimmed
  var GAP = 10;      // space between a covered card's edge and the card over it
  var RADIUS = 16;   // matches the cards' border-radius

  var groups = [];

  function add(cards, frameSel) {
    if (!cards.length) return;
    groups.push({ cards: cards, frame: cards[0].closest(frameSel), last: cards.map(function () { return ''; }) });
  }

  ['#pain-track-left', '#pain-track-right'].forEach(function (track) {
    add(Array.prototype.slice.call(document.querySelectorAll(track + ' .pain-point-slot .pain-point')), '.problem-col-track-wrap');
  });
  add(Array.prototype.slice.call(document.querySelectorAll('.stack-stage .stack-card')), '.stack-stage');

  if (!groups.length) return;

  function update() {
    for (var g = 0; g < groups.length; g++) {
      var grp = groups[g];
      var frame = grp.frame ? grp.frame.getBoundingClientRect() : null;
      for (var i = 0; i < grp.cards.length; i++) {
        var card = grp.cards[i];
        var a = card.getBoundingClientRect();
        var limit = Infinity;

        // Trim at the bottom of the frame, but only when the frame clips.
        if (frame && getComputedStyle(grp.frame).overflow !== 'visible') limit = frame.bottom - 1;

        var next = grp.cards[i + 1];
        if (next) {
          var b = next.getBoundingClientRect();
          if (b.top < a.bottom && b.left < a.right && b.right > a.left) limit = Math.min(limit, b.top - GAP);
        }

        var cut = Math.round(Math.max(0, Math.min(a.height, a.bottom - limit)));
        var key = String(cut);
        if (key === grp.last[i]) continue;
        grp.last[i] = key;

        var clip = cut > 0 ? 'inset(-' + SPILL + 'px 0 ' + cut + 'px 0 round ' + RADIUS + 'px)' : '';
        card.style.clipPath = clip;
        card.style.webkitClipPath = clip;
        card.style.setProperty('--cut', cut + 'px');
      }
    }
  }

  // Run only while one of the stacking sections is on screen.
  var visible = 0;
  var raf = 0;

  function loop() {
    update();
    raf = visible > 0 ? requestAnimationFrame(loop) : 0;
  }

  var sections = [document.getElementById('problem'), document.getElementById('process')].filter(Boolean);

  if ('IntersectionObserver' in window && sections.length) {
    var seen = new Map();
    var watcher = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { seen.set(e.target, e.isIntersecting); });
      visible = 0;
      seen.forEach(function (on) { if (on) visible++; });
      if (visible > 0 && !raf) raf = requestAnimationFrame(loop);
    });
    sections.forEach(function (s) { watcher.observe(s); });
  } else {
    visible = 1;
    raf = requestAnimationFrame(loop);
  }
})();

/*
 * Homepage "What I Build": one service at a time.
 *
 * Desktop: the section pins. Scroll position maps to a continuous value
 * P from 0 to n (n services). The integer part picks the service, the fraction
 * pours orange "water" into its name, and the wavy line beside the list fills
 * down in step. Displayed values ease toward the scroll target every frame, so
 * the motion stays smooth whatever the scroll wheel does.
 *
 * Everywhere: clicking a service switches to it in place.
 */
(function () {
  'use strict';

  var root = document.querySelector('.wib');
  if (!root || !window.KeelChart) return;

  var list = root.querySelector('.wib-list');
  var items = Array.prototype.slice.call(root.querySelectorAll('.wib-item'));
  var names = items.map(function (it) { return it.querySelector('.wib-name'); });
  var chartEls = Array.prototype.slice.call(root.querySelectorAll('.wib .chart'));
  var charts = chartEls.map(function (el) { return window.KeelChart(el); });
  var count = root.querySelector('.wib-count');
  var stageName = root.querySelector('.wib-stage-name');
  var stage = root.querySelector('.wib-stage');
  var wave = root.querySelector('.wib-wave');
  var plan = wave.querySelector('.ww-plan'), fillPath = wave.querySelector('.ww-fill'), head = wave.querySelector('.ww-head');
  var DESKTOP = window.matchMedia('(min-width: 901px)');
  var PER_SERVICE = 900;   // px of scroll each service gets

  var n = items.length, active = -1, visible = false, pin = null;
  var target = 0, shown = 0, lineY = 0, raf = 0;
  var samples = [], waveLen = 0;

  function pad(k) { return (k < 10 ? '0' : '') + k; }

  // ── Wavy line: drawn for the full height of the list, redrawn when the list changes size.
  function drawWave() {
    var h = list.offsetHeight, x0 = 9, amp = 4, period = 26, d = '', len = 0, px = x0, py = 0;
    samples = [];
    for (var y = 0; y <= h; y += 2) {
      var x = x0 + amp * Math.sin((y / period) * Math.PI * 2);
      if (y) len += Math.sqrt((x - px) * (x - px) + (y - py) * (y - py));
      d += (y ? ' L' : 'M') + x.toFixed(2) + ' ' + y;
      samples.push([y, len, x]);
      px = x; py = y;
    }
    plan.setAttribute('d', d);
    fillPath.setAttribute('d', d);
    fillPath.style.strokeDasharray = len + ' ' + len;
    waveLen = len;
  }

  function waveTo(y) {
    if (!samples.length) return;
    var k = Math.max(0, Math.min(samples.length - 1, Math.round(y / 2)));
    fillPath.style.strokeDashoffset = waveLen - samples[k][1];
    head.setAttribute('cx', samples[k][2]);
    head.setAttribute('cy', samples[k][0]);
  }

  // Where on the line a value of P sits: between this name's middle and the next one's.
  function lineFor(p) {
    var i = Math.min(n - 1, Math.floor(p)), f = Math.min(1, p - i);
    var a = names[i].offsetTop + names[i].offsetHeight / 2;
    var b = i < n - 1 ? names[i + 1].offsetTop + names[i + 1].offsetHeight / 2 : list.offsetHeight;
    return a + (b - a) * f;
  }

  // ── Active service
  function set(i) {
    if (i === active) return;
    if (active >= 0) {
      items[active].classList.remove('on');
      items[active].setAttribute('aria-expanded', 'false');
      names[active].style.backgroundPositionY = '';
      chartEls[active].classList.remove('active');
      charts[active].stop();
    }
    active = i;
    items[i].classList.add('on');
    items[i].setAttribute('aria-expanded', 'true');
    chartEls[i].classList.add('active');
    count.textContent = pad(i + 1) + ' / ' + pad(n);
    stageName.textContent = names[i].textContent;
    if (visible) charts[i].start();
  }

  // Orange water rising inside the active name: 0 empty, 1 full.
  function pour(f) {
    var nm = names[active];
    nm.style.backgroundPositionY = (-nm.offsetHeight * f).toFixed(1) + 'px, 0px';
  }

  function render() {
    var i = Math.min(n - 1, Math.floor(shown));
    set(i);
    pour(Math.min(1, shown - i));
    var y = lineFor(shown);
    lineY += (y - lineY) * 0.25;
    waveTo(lineY);
  }

  function tick() {
    shown += (target - shown) * 0.12;
    if (Math.abs(target - shown) < 0.0005) shown = target;
    render();
    raf = Math.abs(target - shown) > 0.0005 || Math.abs(lineFor(shown) - lineY) > 0.5 ? requestAnimationFrame(tick) : 0;
  }

  function goTo(p) {
    target = Math.max(0, Math.min(n - 0.0001, p));
    if (!raf) raf = requestAnimationFrame(tick);
  }

  // ── Clicks: switch to that service in place.
  function jump(i) {
    if (pin && DESKTOP.matches) {
      // Land a little way into the service so its name is already part filled.
      var top = pin.start + ((i + 0.15) / n) * (pin.end - pin.start);
      window.scrollTo({ top: Math.ceil(top), behavior: 'instant' });
    } else {
      goTo(i + 0.9999);
      var r = stage.getBoundingClientRect();
      if (r.top < 80 || r.bottom > window.innerHeight) stage.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }

  items.forEach(function (it, i) {
    it.addEventListener('click', function () { jump(i); });
    it.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); jump(i); }
    });
  });

  new IntersectionObserver(function (es) {
    visible = es[0].isIntersecting;
    if (active < 0) return;
    if (visible) charts[active].start(); else charts[active].stop();
  }, { threshold: 0.2 }).observe(stage);

  if (window.ResizeObserver) new ResizeObserver(function () { drawWave(); render(); }).observe(list);

  set(0);
  drawWave();
  lineY = lineFor(0);
  render();

  if (DESKTOP.matches && window.gsap && window.ScrollTrigger) {
    pin = ScrollTrigger.create({
      trigger: '#offerings',
      start: 'top top',
      end: '+=' + (n * PER_SERVICE),
      pin: true,
      pinSpacing: true,
      onUpdate: function (self) { goTo(self.progress * n); },
      onRefresh: function () { charts.forEach(function (c) { c.layout(); }); drawWave(); render(); }
    });
    ScrollTrigger.sort();
    ScrollTrigger.refresh();
  } else {
    goTo(0.9999);
  }
})();

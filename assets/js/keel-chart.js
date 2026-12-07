/*
 * Sea chart: the keel sails a course through a service's waypoints,
 * leaving an orange wake and lighting each waypoint as it passes.
 *
 * Markup: .chart > svg.route (path.route-plan, path.route-wake), img.vessel, .wps > .wp > .wp-mark
 * KeelChart(el) returns { start, stop, layout }. Charts with [data-auto] start when on screen.
 */
(function () {
  'use strict';

  var REDUCED = window.matchMedia('(prefers-reduced-motion: reduce)');
  var SAIL_MS = 6500, REST_MS = 2600;

  function KeelChart(chart) {
    var wps = Array.prototype.slice.call(chart.querySelectorAll('.wp'));
    var plan = chart.querySelector('.route-plan');
    var wake = chart.querySelector('.route-wake');
    var vessel = chart.querySelector('.vessel');
    var stops = [], len = 0, t0 = 0, raf = 0;

    // Smooth course through the waypoint centres (Catmull-Rom as cubic Beziers).
    function layout() {
      var box = chart.getBoundingClientRect();
      if (!box.width) return;
      var pts = wps.map(function (w) {
        var r = w.querySelector('.wp-mark').getBoundingClientRect();
        return [r.left + r.width / 2 - box.left, r.top + r.height / 2 - box.top];
      });
      var d = 'M' + pts[0][0] + ' ' + pts[0][1];
      for (var i = 0; i < pts.length - 1; i++) {
        var p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
        var c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
        var c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
        d += ' C' + c1.join(' ') + ' ' + c2.join(' ') + ' ' + p2.join(' ');
      }
      plan.setAttribute('d', d);
      wake.setAttribute('d', d);
      len = wake.getTotalLength();
      wake.style.strokeDasharray = len;
      stops = pts.map(function (p) {
        var best = 0, bestD = Infinity;
        for (var s = 0; s <= len; s += 4) {
          var q = wake.getPointAtLength(s), dd = (q.x - p[0]) * (q.x - p[0]) + (q.y - p[1]) * (q.y - p[1]);
          if (dd < bestD) { bestD = dd; best = s; }
        }
        return best;
      });
    }

    function draw(dist) {
      if (!len) return;
      wake.style.strokeDashoffset = len - dist;
      var p = wake.getPointAtLength(dist), q = wake.getPointAtLength(Math.min(len, dist + 2));
      var tilt = Math.atan2(q.y - p.y, q.x - p.x) * 180 / Math.PI;
      var w = vessel.offsetWidth, h = vessel.offsetHeight;
      vessel.style.transform = 'translate(' + (p.x - w / 2) + 'px,' + (p.y - h * 0.9) + 'px) rotate(' + Math.max(-25, Math.min(25, tilt * 0.35)) + 'deg)';
      wps.forEach(function (wp, k) { wp.classList.toggle('on', dist >= stops[k] - 1); });
    }

    function frame(now) {
      if (!t0) t0 = now;
      var e = now - t0;
      if (e < SAIL_MS) {
        var x = e / SAIL_MS, eased = x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2;
        draw(eased * len);
      } else if (e < SAIL_MS + REST_MS) {
        draw(len);
      } else {
        t0 = now;
      }
      raf = requestAnimationFrame(frame);
    }

    function start() {
      layout();
      chart.classList.add('sailing');
      if (REDUCED.matches) { draw(len); return; }
      if (raf) cancelAnimationFrame(raf);
      t0 = 0;
      draw(0);
      raf = requestAnimationFrame(frame);
    }

    function stop() {
      if (raf) cancelAnimationFrame(raf);
      raf = 0;
    }

    layout();
    draw(0);
    window.addEventListener('resize', function () { layout(); if (!raf) draw(REDUCED.matches ? len : 0); });
    return { start: start, stop: stop, layout: layout };
  }

  window.KeelChart = KeelChart;

  Array.prototype.forEach.call(document.querySelectorAll('.chart[data-auto]'), function (el) {
    var c = KeelChart(el), running = false;
    new IntersectionObserver(function (es) {
      if (es[0].isIntersecting && !running) { running = true; c.start(); }
      else if (!es[0].isIntersecting && running) { running = false; c.stop(); }
    }, { threshold: 0.3 }).observe(el);
  });
})();

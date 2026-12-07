    // Page entrance
    gsap.fromTo(".svc-card", {opacity:0, y:40}, {opacity:1, y:0, duration:1, ease:"power3.out", delay:0.2});
    gsap.utils.toArray('.get-item').forEach((el, k) => gsap.fromTo(el, {opacity:0, y:20}, {opacity:1, y:0, duration:.7, delay:k*0.05, ease:'power3.out', scrollTrigger:{trigger:'.get-list', start:'top 85%'}}));

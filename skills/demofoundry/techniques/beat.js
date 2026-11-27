/* Beat harness — isolate ONE beat, watch N variants side by side on one clock.
 *
 * This is deliberately NOT a HyperFrames composition: the page root carries no
 * data-composition-id and no data-start, so `hyperframes check` ignores it and
 * it can never be mistaken for a second root composition.
 *
 * Contract for a beat file:
 *   Beat.grid({
 *     name, duration, cols,
 *     variants: [{ label, ...params }],
 *     build(stage, v) { ...populate stage...; return gsap.timeline({paused:true}); }
 *   })
 * `build` must return a PAUSED timeline. The harness drives every variant with
 * .time(t) off a single clock, so beats stay seek-safe exactly like production.
 */
window.Beat = (function () {
  const W = 1920, H = 1080;

  function grid(cfg) {
    const variants = cfg.variants;
    const cols = cfg.cols || (variants.length > 1 ? 2 : 1);
    const dur = cfg.duration;

    document.body.innerHTML =
      '<div id="beat-head"><h1>' + cfg.name + '</h1><span>' +
        variants.length + ' variants · ' + dur.toFixed(2) + 's · click a cell to solo</span></div>' +
      '<div id="beat-grid"></div>' +
      '<div id="beat-bar">' +
        '<button id="beat-play">Pause</button>' +
        '<input id="beat-scrub" type="range" min="0" max="' + dur + '" step="0.0167" value="0">' +
        '<span id="beat-time"></span>' +
        '<select id="beat-speed">' +
          '<option value="1">1x</option><option value="0.5">0.5x</option>' +
          '<option value="0.25">0.25x</option><option value="2">2x</option>' +
        '</select>' +
        '<span id="beat-hint">space play · ←/→ one frame · click a cell to solo</span>' +
      '</div>';

    const gridEl = document.getElementById('beat-grid');
    const cells = variants.map(function (v) {
      const cell = document.createElement('div');
      cell.className = 'beat-cell';
      cell.innerHTML =
        '<div class="beat-viewport"><div class="beat-stage"></div></div>' +
        '<div class="beat-label"><b>' + v.label + '</b><code>' + params(v) + '</code></div>';
      gridEl.appendChild(cell);
      const stage = cell.querySelector('.beat-stage');
      const tl = cfg.build(stage, v);
      tl.pause();
      cell.addEventListener('click', function () { solo(cell); });
      return { cell: cell, stage: stage, tl: tl };
    });

    // ---- layout: scale each 1920x1080 stage to its cell -------------------
    let soloed = null;
    function solo(cell) {
      soloed = (soloed === cell) ? null : cell;
      cells.forEach(function (c) { c.cell.classList.toggle('solo', c.cell === soloed); });
      layout();
    }
    function layout() {
      const n = soloed ? 1 : cols;
      gridEl.style.gridTemplateColumns = 'repeat(' + n + ', 1fr)';
      cells.forEach(function (c) {
        c.cell.style.display = (soloed && c.cell !== soloed) ? 'none' : '';
      });
      const cw = (soloed ? soloed : cells[0].cell).getBoundingClientRect().width;
      const s = cw / W;
      cells.forEach(function (c) {
        c.stage.style.transform = 'scale(' + s + ')';
        c.cell.querySelector('.beat-viewport').style.height = (H * s) + 'px';
      });
    }
    window.addEventListener('resize', layout);

    // ---- one clock for every variant --------------------------------------
    let t = 0, playing = true, speed = 1, last = performance.now();
    const scrub = document.getElementById('beat-scrub');
    const time = document.getElementById('beat-time');
    const play = document.getElementById('beat-play');

    function seek(nt) {
      t = (nt % dur + dur) % dur;
      cells.forEach(function (c) { c.tl.time(t); });
      scrub.value = t;
      time.textContent = t.toFixed(3) + 's · f' + Math.round(t * 60);
    }
    function frame(now) {
      if (playing) seek(t + (now - last) / 1000 * speed);
      last = now;
      requestAnimationFrame(frame);
    }
    play.onclick = function () { playing = !playing; play.textContent = playing ? 'Pause' : 'Play'; };
    scrub.oninput = function () { playing = false; play.textContent = 'Play'; seek(+scrub.value); };
    document.getElementById('beat-speed').onchange = function (e) { speed = +e.target.value; };
    document.addEventListener('keydown', function (e) {
      if (e.code === 'Space') { e.preventDefault(); play.click(); }
      if (e.code === 'ArrowLeft') { playing = false; play.textContent = 'Play'; seek(t - 1 / 60); }
      if (e.code === 'ArrowRight') { playing = false; play.textContent = 'Play'; seek(t + 1 / 60); }
    });

    layout();
    seek(0);
    requestAnimationFrame(frame);
  }

  function params(v) {
    if (v.spec) return v.spec;                       // hand-written summary wins
    return Object.keys(v).filter(function (k) { return k !== 'label' && k !== 'id'; })
      .map(function (k) { return k + '=' + v[k]; }).join('  ');
  }

  return { grid: grid };
})();

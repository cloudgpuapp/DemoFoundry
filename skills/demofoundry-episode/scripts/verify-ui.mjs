/** Browser QA primitives. Takes a Puppeteer-compatible page; no machine-specific imports. */
import assert from 'node:assert/strict';

export async function seekFrame(page, time, {timelineId, fps = 30, timeout = 15000} = {}) {
  assert.ok(timelineId, 'Supply the actual composition timelineId');
  assert.ok(Number.isFinite(time) && time >= 0 && Number.isFinite(fps) && fps > 0);
  const frame = Math.round(time * fps);
  const target = frame / fps;
  // Chrome can suspend requestAnimationFrame in an inactive tab.
  if (page.bringToFront) await page.bringToFront();
  await page.evaluate(async t => {
    if (!window.__player?.seek) throw new Error('HyperFrames player is not ready');
    window.__player.pause();
    await window.__player.seek(t);
  }, target);
  await page.waitForFunction(({id, target, fps}) => {
    const tl = window.__timelines?.[id];
    return tl && Math.abs(tl.time() - target) < .51 / fps;
  }, {timeout}, {id: timelineId, target, fps});
  // Let asynchronous media/layout application finish before reading the actual frame.
  const actual = await page.evaluate(async id => {
    await document.fonts.ready;
    await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
    return window.__timelines[id].time();
  }, timelineId);
  assert.ok(Math.abs(actual - target) < .51 / fps, `Seek drifted: requested ${target}, actual ${actual}`);
  return {requested: time, frame, target, actual};
}

export async function readUiState(page, selectors) {
  const state = await page.evaluate(selectors => {
    function visible(el) {
      for (let n = el; n instanceof Element; n = n.parentElement) {
        const s = getComputedStyle(n);
        if (s.display === 'none' || s.visibility === 'hidden' || Number(s.opacity) < .001) return false;
      }
      const r = el.getBoundingClientRect();
      return r.width > 0 && r.height > 0;
    }
    return Object.fromEntries(selectors.map(selector => [selector, [...document.querySelectorAll(selector)].map(el => {
      const r = el.getBoundingClientRect();
      const shown = visible(el);
      return {visible: shown, text: shown ? (el.innerText ?? el.textContent).trim() : '',
        rect: [r.x, r.y, r.width, r.height].map(v => Math.round(v * 1000) / 1000),
        media: el instanceof HTMLMediaElement ? {src: el.currentSrc || el.getAttribute('src'), time: el.currentTime,
          ready: el.readyState, width: el.videoWidth || null, height: el.videoHeight || null} : null};
    })]));
  }, selectors);
  for (const selector of selectors) assert.ok(state[selector].length, `Missing state target: ${selector}`);
  return state;
}

export function assertSameState(expected, actual, {pixelTolerance = .1, mediaTolerance = 1 / 30} = {}) {
  assert.deepEqual(Object.keys(actual), Object.keys(expected));
  for (const selector of Object.keys(expected)) {
    assert.equal(actual[selector].length, expected[selector].length, `Node count: ${selector}`);
    expected[selector].forEach((a, i) => {
      const b = actual[selector][i];
      assert.equal(b.visible, a.visible, `Visibility: ${selector}[${i}]`);
      assert.equal(b.text, a.text, `Visible text: ${selector}[${i}]`);
      if (!a.visible) return;
      a.rect.forEach((v, j) => assert.ok(Math.abs(v-b.rect[j]) <= pixelTolerance, `Geometry: ${selector}[${i}][${j}]`));
      assert.equal(Boolean(b.media), Boolean(a.media));
      if (a.media) {
        assert.ok(a.media.ready >= 2 && b.media.ready >= 2, `Media not decoded: ${selector}`);
        assert.equal(b.media.src, a.media.src, `Media source: ${selector}`);
        assert.equal(b.media.width, a.media.width, `Media width: ${selector}`);
        assert.equal(b.media.height, a.media.height, `Media height: ${selector}`);
        assert.ok(Math.abs(b.media.time-a.media.time) <= mediaTolerance, `Media time: ${selector}`);
      }
    });
  }
}

export async function auditSeekRoutes(openPage, time, afterTime, selectors, options) {
  assert.ok(afterTime > time, 'Backward seek requires a later starting time');
  const fresh = await openPage();
  const travel = await openPage();
  try {
    const directFrame = await seekFrame(fresh, time, options);
    const direct = await readUiState(fresh, selectors);
    await seekFrame(travel, Math.max(0, time-.5), options);
    await seekFrame(travel, time, options);
    const forward = await readUiState(travel, selectors);
    await seekFrame(travel, afterTime, options);
    const backwardFrame = await seekFrame(travel, time, options);
    const backward = await readUiState(travel, selectors);
    assertSameState(direct, forward, {mediaTolerance: 1 / (options.fps || 30)});
    assertSameState(direct, backward, {mediaTolerance: 1 / (options.fps || 30)});
    return {directFrame, backwardFrame, direct, forward, backward};
  } finally {
    await fresh.close();
    await travel.close();
  }
}

export async function hitTarget(page, selector, x, y) {
  return page.evaluate(({selector, x, y}) => {
    const el = document.querySelector(selector);
    if (!el) throw new Error(`Missing click target: ${selector}`);
    const r = el.getBoundingClientRect();
    const hit = document.elementFromPoint(x, y);
    return {inside: x >= r.left && x <= r.right && y >= r.top && y <= r.bottom,
      hit: Boolean(hit && (hit === el || el.contains(hit))), actual: hit?.id || hit?.tagName || null,
      rect: [r.x, r.y, r.width, r.height]};
  }, {selector, x, y});
}

export async function pathTipError(page, pathSelector, cursorSelector, tip = [11, 6]) {
  return page.evaluate(({pathSelector, cursorSelector, tip}) => {
    const line = document.querySelector(pathSelector);
    const cursor = document.querySelector(cursorSelector);
    const length = line.getTotalLength();
    const dash = parseFloat(getComputedStyle(line).strokeDashoffset);
    const normalizedLength = Number(line.getAttribute('pathLength')) || length;
    const p = line.getPointAtLength(Math.max(0, Math.min(length, length*(1-dash/normalizedLength))));
    const end = new DOMPoint(p.x, p.y).matrixTransform(line.getScreenCTM());
    const point = new DOMPoint(...tip).matrixTransform(cursor.getScreenCTM());
    return {error: Math.hypot(end.x-point.x, end.y-point.y), end: [end.x, end.y], tip: [point.x, point.y]};
  }, {pathSelector, cursorSelector, tip});
}

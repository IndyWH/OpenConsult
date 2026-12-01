// The sound check in the section Alba of Settings (spec 15.15, rulings 6
// and 13; V1_LESSONS 1.8 and 4.18). A press opens the microphone as the
// live page does, the three switches asked off and 48,000 samples a second
// asked (15.9, ruling 32), and sends its pieces on the check's own line.
// The app hands back the owner's sentence; the page plays it in the same
// context, never later than 1.5 s after it came and stopped by its own
// timer at its length, and says played, then ended or failed. The app
// measures; the page asks Did you hear Alba clearly?; the app's result is
// said here, as the app worded it. Where the app says no, the press stays
// off with the reason beside it, as the app drew it.
(function () {
  const run = document.getElementById('alba-check-run');
  const press = document.getElementById('run-alba-check');
  if (!run || !press) return;
  const WORDS = JSON.parse(document.getElementById('alba-check-words').textContent);
  const says = document.getElementById('alba-check-says');
  const ask = document.getElementById('alba-check-ask');
  const ASKED_RATE = 48000, PIECE_S = 0.25, START_LIMIT_MS = 1500;
  let socket = null, context = null, stream = null, worklet = null, queue = new Int16Array(0), header = null;
  let playing = null, done = false;

  function say(text) { says.textContent = text || ''; }
  function send(message) { if (socket && socket.readyState === WebSocket.OPEN) socket.send(JSON.stringify(message)); }
  if (!press.dataset.reason) press.disabled = false;

  function stopAll() {
    if (playing) { clearTimeout(playing.timer); clearTimeout(playing.startTimer); try { playing.source.stop(); } catch (e) { /* stopped */ } playing = null; }
    if (worklet) worklet.disconnect();
    if (stream) stream.getTracks().forEach(function (track) { track.stop(); });
    if (context) context.close();
    worklet = stream = context = null;
    ask.hidden = true;
    press.disabled = false;
  }

  function toInt16(float32) {
    const out = new Int16Array(float32.length);
    for (let i = 0; i < float32.length; i++) {
      const s = Math.max(-1, Math.min(1, float32[i]));
      out[i] = s < 0 ? s * 0x8000 : s * 0x7fff;
    }
    return out;
  }

  function enqueue(samples, pieceSamples) {
    const joined = new Int16Array(queue.length + samples.length);
    joined.set(queue); joined.set(samples, queue.length);
    queue = joined;
    while (queue.length >= pieceSamples) {
      if (socket && socket.readyState === WebSocket.OPEN) socket.send(queue.slice(0, pieceSamples).buffer);
      queue = queue.slice(pieceSamples);
    }
  }

  function finish(event, reason) {
    if (!playing || playing.done) return;
    playing.done = true;
    clearTimeout(playing.timer); clearTimeout(playing.startTimer);
    try { playing.source.onended = null; playing.source.stop(); } catch (e) { /* stopped already */ }
    const message = {type: 'alba', event: event};
    if (reason) message.reason = reason;
    send(message);
    if (event === 'ended') say(WORDS.CHECK_MEASURING);
  }

  // Her sound, in the page's one context; the same rules as on the live page.
  function play(buffer) {
    const h = header;
    header = null;
    if (!h) return;
    const received = performance.now();
    playing = {done: false, startAt: null, timer: null, startTimer: null, source: null, soundS: h.sound_s};
    playing.startTimer = setTimeout(function () { if (playing && playing.startAt === null) finish('failed', 'it could not begin within 1.5 s'); }, START_LIMIT_MS);
    try {
      const pcm = new Int16Array(buffer);
      const audio = context.createBuffer(1, pcm.length, h.rate);
      const channel = audio.getChannelData(0);
      for (let i = 0; i < pcm.length; i++) channel[i] = pcm[i] / 32768;
      const source = context.createBufferSource();
      source.buffer = audio;
      source.connect(context.destination);
      playing.source = source;
      const timerEnd = function () {
        if (!playing || playing.done) return;
        const at = context.currentTime - playing.startAt;
        if (at < playing.soundS - 0.1) finish('failed', 'the page held her sound');
        else finish('ended');
      };
      source.onended = timerEnd;
      if (performance.now() - received > START_LIMIT_MS) { finish('failed', 'it could not begin within 1.5 s'); return; }
      source.start();
      playing.startAt = context.currentTime;
      clearTimeout(playing.startTimer);
      playing.timer = setTimeout(timerEnd, h.sound_s * 1000);
      send({type: 'alba', event: 'played'});
      say(WORDS.CHECK_SPEAKING);
    } catch (error) {
      finish('failed', error && error.message ? error.message : String(error));
    }
  }

  async function devices(track) {
    let speaker = WORDS.NOT_TOLD;
    try {
      const outputs = (await navigator.mediaDevices.enumerateDevices()).filter(function (d) { return d.kind === 'audiooutput'; });
      const chosen = outputs.find(function (d) { return d.deviceId === 'default'; }) || outputs[0];
      if (chosen && chosen.label) speaker = chosen.label;
    } catch (error) { /* the browser does not say */ }
    send({type: 'devices', speaker: speaker, microphone: track && track.label ? track.label : WORDS.NOT_TOLD});
  }

  async function begin() {
    try {
      stream = await navigator.mediaDevices.getUserMedia({audio: {
        channelCount: 1, echoCancellation: false, noiseSuppression: false, autoGainControl: false}});
    } catch (error) {
      send({type: 'alba', event: 'mic_refused', reason: error && error.message ? error.message : String(error)});
      return;
    }
    context = new AudioContext({sampleRate: ASKED_RATE});
    if (context.state === 'suspended') await context.resume();
    const source = context.createMediaStreamSource(stream);
    const applied = stream.getAudioTracks()[0].getSettings();
    send({type: 'capture', echo_cancellation: 'echoCancellation' in applied ? applied.echoCancellation : null,
          noise_suppression: 'noiseSuppression' in applied ? applied.noiseSuppression : null,
          auto_gain: 'autoGainControl' in applied ? applied.autoGainControl : null, rate: context.sampleRate});
    await devices(stream.getAudioTracks()[0]);
    await context.audioWorklet.addModule('/static/recorder-worklet.js?v=' + run.dataset.workletMark);
    worklet = new AudioWorkletNode(context, 'pcm-forwarder');
    const pieceSamples = Math.round(context.sampleRate * PIECE_S);
    worklet.port.onmessage = function (event) { enqueue(toInt16(event.data), pieceSamples); };
    source.connect(worklet);
    say(WORDS.CHECK_LISTENING);
  }

  press.addEventListener('click', function () {
    press.disabled = true;
    done = false;
    say('');
    const proto = location.protocol === 'https:' ? 'wss' : 'ws';
    socket = new WebSocket(proto + '://' + location.host + '/settings/alba/check');
    socket.binaryType = 'arraybuffer';
    socket.onopen = function () { begin(); };
    socket.onmessage = function (event) {
      if (typeof event.data !== 'string') { play(event.data); return; }
      const message = JSON.parse(event.data);
      if (message.type === 'alba') header = message;
      else if (message.type === 'ask') { ask.hidden = false; document.getElementById('alba-heard-yes').focus(); }
      else if (message.type === 'refused' || message.type === 'result') {
        done = true;
        say(message.sentence);
        stopAll();
        if (message.type === 'result' && message.passed) setTimeout(function () { location.assign('/settings?done=alba-check#alba-check'); }, 1500);
      }
    };
    socket.onclose = function () { if (!done) { say(WORDS.CHECK_LINE_LOST); stopAll(); } };
  });
  ask.querySelectorAll('[data-answer]').forEach(function (button) {
    button.addEventListener('click', function () { send({type: 'answer', answer: button.dataset.answer}); ask.hidden = true; say(WORDS.CHECK_MEASURING); });
  });
  window.addEventListener('pagehide', function () { if (playing) finish('failed', 'the page went'); stopAll(); });
})();

// Alba's sound on the live page (spec 15.15, rulings 4, 5, 9 and 12; R6,
// R15, R16): the playing of the sound the app hands over, and what a press
// sends; the press itself and its marks are drawn in panels.js. The page
// sends the pass and the place of a question, never its words.
// It never begins her sound later than 1.5 s after it was handed it, and
// stops it by its own timer at its length, whatever its audio is doing,
// so nothing of her sounds after the app's silence has ended by itself.
// It says played, then ended, stopped or failed, with where it was and
// the samples of the microphone it still holds back, on the same line
// that carries the microphone's sound. What to show comes from the app.
(function () {
  const page = document.getElementById('live');
  if (!page) return;
  const START_LIMIT_MS = 1500;
  let context = null, source = null, header = null, playing = null, refused = null, devices = null, asking = false;
  function send(message) { if (window.liveSend) window.liveSend(message); }
  function held() { return window.liveHeld ? window.liveHeld() : 0; }
  function position() {
    if (!playing || playing.startAt === null || !context) return 0;
    return Math.max(0, Math.min(playing.soundS, context.currentTime - playing.startAt));
  }

  // The end of a playing, said once: ended, stopped or failed, or nothing said when the line has gone.
  function finish(event, reason, quiet) {
    if (!playing || playing.done) return;
    const at = position();
    playing.done = true;
    clearTimeout(playing.timer); clearTimeout(playing.startTimer);
    try { if (source) { source.onended = null; source.stop(); } } catch (error) { /* stopped already */ }
    source = null;
    const span = playing.span;
    playing = null;
    if (quiet) return;
    const message = {type: 'alba', event: event, span: span, held: held(), at_s: at};
    if (reason) message.reason = reason;
    send(message);
  }

  // The page's own timer at the sound's length: if the audio was held and did not play it all, the patient did not
  // hear it all, so the page says failed with where it was, never ended (R16: told only when heard to the end).
  function timerEnd() {
    if (!playing) return;
    if (position() < playing.soundS - 0.1) finish('failed', 'the page held her sound');
    else finish('ended');
  }

  function play(buffer) {
    const h = header;
    header = null;
    if (!h) return;
    const received = performance.now();
    playing = {span: h.span, soundS: h.sound_s, startAt: null, done: false, timer: null, startTimer: null};
    playing.startTimer = setTimeout(function () {
      if (playing && playing.span === h.span && playing.startAt === null) finish('failed', 'it could not begin within 1.5 s');
    }, START_LIMIT_MS);
    try {
      context = window.liveContext;           // the page's one sound context, at the rate asked (15.9, ruling 32)
      if (!context) throw new Error('the microphone has not started');
      const pcm = new Int16Array(buffer);
      const audio = context.createBuffer(1, pcm.length, h.rate);
      const channel = audio.getChannelData(0);
      for (let i = 0; i < pcm.length; i++) channel[i] = pcm[i] / 32768;
      source = context.createBufferSource();
      source.buffer = audio;
      source.connect(context.destination);
      source.onended = function () { if (playing && playing.span === h.span) timerEnd(); };
      const begin = function () {
        if (!playing || playing.span !== h.span || playing.done) return;
        if (performance.now() - received > START_LIMIT_MS) { finish('failed', 'it could not begin within 1.5 s'); return; }
        source.start();
        playing.startAt = context.currentTime;
        clearTimeout(playing.startTimer);
        playing.timer = setTimeout(timerEnd, h.sound_s * 1000);
        send({type: 'alba', event: 'played', span: h.span});
      };
      if (context.state === 'suspended') context.resume().then(begin, function (error) { finish('failed', String(error)); });
      else begin();
    } catch (error) {
      finish('failed', error && error.message ? error.message : String(error));
    }
  }

  function press(pass, place) {
    // The page's sound context is woken inside the press, which the browser needs before any sound.
    try {
      if (window.liveContext && window.liveContext.state === 'suspended') window.liveContext.resume();
    } catch (error) { /* said when the sound comes */ }
    refused = null;
    asking = true;
    send({type: 'ask', pass: pass, place: place});
  }

  function stopPressed() {
    if (playing) finish('stopped');
    else send({type: 'stop_alba'});
  }

  async function readDevices(stream, words) {
    const track = stream && stream.getAudioTracks()[0];
    let speaker = words.NOT_TOLD;
    try {
      const outputs = (await navigator.mediaDevices.enumerateDevices()).filter(function (d) { return d.kind === 'audiooutput'; });
      const chosen = outputs.find(function (d) { return d.deviceId === 'default'; }) || outputs[0];
      if (chosen && chosen.label) speaker = chosen.label;
    } catch (error) { /* the browser does not say */ }
    devices = {type: 'devices', speaker: speaker, microphone: track && track.label ? track.label : words.NOT_TOLD};
    send(devices);
  }

  window.alba = {
    // The microphone has started: its name and the speaker's, now and whenever the browser's devices change.
    devices: function (stream, words) {
      readDevices(stream, words);
      if (navigator.mediaDevices && navigator.mediaDevices.addEventListener) {
        navigator.mediaDevices.addEventListener('devicechange', function () { readDevices(stream, words); });
      }
    },
    connected: function () { if (devices) send(devices); },
    message: function (message, words) {
      if (message.type === 'alba') { header = message; asking = false; return; }
      if (message.type === 'alba_refused') { refused = message.sentence; asking = false; if (window.liveRender) window.liveRender(); }
    },
    sound: function (buffer) { play(buffer); },
    lineGone: function () { finish(null, null, true); },
    stopForStop: function () { finish('stopped'); },
    press: press,
    stopPressed: stopPressed,
    // Stop Alba pressed on another page of this consultation: this page plays her, so it stops her and says where.
    stopAsked: function (span) { if (playing && playing.span === span) finish('stopped'); },
    asking: function () { return asking; },
    refused: function () { return refused; },
  };
  window.addEventListener('pagehide', function () { finish(null, null, true); });
})();

// The live page's connection and sound (spec 15.10, The live page, The
// recording; 15.9 ruling 7; 11.5 rule 3). The microphone is opened with
// echo cancellation, noise suppression and automatic gain all off; the
// values the browser applied and the session's rate go to the app first;
// then 16-bit PCM at that rate, in pieces of a quarter of a second, on
// the socket. The state the app sends is handed to the table of handlers
// in panels.js; no state is worked out here. Stop is a form post: the
// microphone is stopped first, and the post acts with or without the
// socket.
(function () {
  const page = document.getElementById('live');
  if (!page) return;
  const WORDS = JSON.parse(document.getElementById('words').textContent);
  const consultationId = Number(page.dataset.consultation);
  const pieceSeconds = Number(page.dataset.pieceSeconds);
  const render = window.panels ? window.panels.render : function () {};
  const note = document.getElementById('connection');
  let socket = null;
  let stopped = false;
  let queue = new Int16Array(0);
  let opened = false;
  let lastState = null;

  function say(text) { if (note) note.textContent = text || ''; }

  function connect() {
    const proto = location.protocol === 'https:' ? 'wss' : 'ws';
    socket = new WebSocket(proto + '://' + location.host + '/consultations/' + consultationId + '/sound');
    socket.binaryType = 'arraybuffer';
    socket.onopen = function () {
      say(opened ? WORDS.SOCKET_BACK : ''); opened = true;
      if (window.capture) sendCapture(window.capture);
      if (window.alba) window.alba.connected();
    };
    socket.onmessage = function (event) {
      // Alba's sound comes as bytes, after its header (15.15, ruling 4).
      if (typeof event.data !== 'string') { if (window.alba) window.alba.sound(event.data); return; }
      const message = JSON.parse(event.data);
      if (message.type === 'alba' || message.type === 'alba_refused') { if (window.alba) window.alba.message(message, WORDS); return; }
      if (message.type !== 'state') return;
      if (message.state.state !== 'live') { window.location.reload(); return; }
      lastState = message.state;
      render(message.state, WORDS);
    };
    socket.onclose = function () {
      if (window.alba) window.alba.lineGone();          // her sound stops with the line: the app ends her span there
      if (stopped) return;
      say(WORDS.SOCKET_LOST); setTimeout(connect, 1000);
    };
  }

  // The microphone's samples the page holds that are not yet sent: the app counts Alba's tail after them.
  window.liveHeld = function () { return queue.length; };
  window.liveRender = function () { if (lastState) render(lastState, WORDS); };

  window.liveSend = function (message) {
    if (socket && socket.readyState === WebSocket.OPEN) socket.send(JSON.stringify(message));
  };

  function sendCapture(capture) {
    if (socket && socket.readyState === WebSocket.OPEN) socket.send(JSON.stringify({type: 'capture', ...capture}));
  }

  function sendPiece(samples) {
    if (socket && socket.readyState === WebSocket.OPEN) socket.send(samples.buffer);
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
      sendPiece(queue.slice(0, pieceSamples));
      queue = queue.slice(pieceSamples);
    }
  }

  const ASKED_RATE = 48000;

  async function startMicrophone() {
    let stream;
    try {
      stream = await navigator.mediaDevices.getUserMedia({audio: {
        channelCount: 1, echoCancellation: false, noiseSuppression: false, autoGainControl: false}});
    } catch (error) {
      say(WORDS.MIC_REFUSED.replace('{reason}', error && error.message ? error.message : String(error)));
      return;
    }
    // The page always asks for 48,000 samples a second (spec 15.9, ruling
    // 32): the browser converts when the microphone or the speakers run at
    // another rate. A browser that does not give it is said at once, not
    // found out at Stop; nothing is tried at another rate.
    let context, source;
    try {
      context = new AudioContext({sampleRate: ASKED_RATE});
      source = context.createMediaStreamSource(stream);
    } catch (error) {
      say(WORDS.RATE_NOT_GIVEN.replace('{found}', error && error.message ? error.message : String(error)));
      stream.getTracks().forEach(function (track) { track.stop(); });
      return;
    }
    if (context.sampleRate !== ASKED_RATE) say(WORDS.RATE_NOT_GIVEN.replace('{found}', String(context.sampleRate)));
    if (context.state === 'suspended') await context.resume();
    window.liveContext = context;              // Alba's sound plays in the same context (15.15, ruling 4)
    const applied = stream.getAudioTracks()[0].getSettings();
    window.capture = {
      echo_cancellation: 'echoCancellation' in applied ? applied.echoCancellation : null,
      noise_suppression: 'noiseSuppression' in applied ? applied.noiseSuppression : null,
      auto_gain: 'autoGainControl' in applied ? applied.autoGainControl : null,
      rate: context.sampleRate,
    };
    sendCapture(window.capture);
    if (window.alba) window.alba.devices(stream, JSON.parse(document.getElementById('alba-words').textContent));
    // The worklet's address carries the mark of its file, as every script the page names does: a stored older copy is never run.
    await context.audioWorklet.addModule('/static/recorder-worklet.js?v=' + page.dataset.workletMark);
    const worklet = new AudioWorkletNode(context, 'pcm-forwarder');
    const pieceSamples = Math.round(context.sampleRate * pieceSeconds);
    worklet.port.onmessage = function (event) { if (!stopped) enqueue(toInt16(event.data), pieceSamples); };
    source.connect(worklet);
    window.stopMicrophone = function () {
      stopped = true;
      worklet.disconnect();
      stream.getTracks().forEach(function (track) { track.stop(); });
    };
  }

  const stopForm = document.getElementById('stop-form');
  if (stopForm) stopForm.addEventListener('submit', function () {
    if (window.alba) window.alba.stopForStop();        // her sound first (15.15, ruling 9)
    if (window.stopMicrophone) window.stopMicrophone();
    stopped = true;
    document.getElementById('stop').disabled = true;
    document.getElementById('stop').textContent = WORDS_STOPPING;
  });
  const WORDS_STOPPING = page.dataset.stopping;

  connect();
  startMicrophone();
  lastState = JSON.parse(document.getElementById('state').textContent);
  render(lastState, WORDS);
})();

// The live page's panels: a table of handlers, one for each panel, each
// rendering the state the app sends (spec 15.10, The live page; V1_LESSONS
// 5.4). No state is worked out here: what to show, which alarm is current,
// which is earlier, whether a list is kept from an earlier pass, all come
// from the app. Text goes in through textContent, never as HTML.
(function () {
  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = text;
    return node;
  }
  function fill(template, values) {
    return template.replace(/\{(\w+)\}/g, function (_, key) { return values[key] === undefined ? '' : values[key]; });
  }
  function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }
  function list(title, items, words, keyOf) {
    const wrap = el('div');
    wrap.appendChild(el('h3', 'mark', title));
    const ul = el('ul', 'panel-list');
    if (!items.length) ul.appendChild(el('li', 'mark', '—'));
    items.forEach(function (item) { ul.appendChild(el('li', null, keyOf(item))); });
    wrap.appendChild(ul);
    return wrap;
  }

  const handlers = {
    transcript: function (state, words) {
      const node = document.getElementById('transcript');
      clear(node);
      const lines = state.transcript.lines;
      if (!lines.length && !state.transcript.partial) node.appendChild(el('p', 'mark', words.WAITING_FOR_WORDS));
      // Alba's words at their place by time, in a look of their own and with no number: never a line (15.15, ruling 4).
      const said = (state.alba && state.alba.said) || [];
      let k = 0;
      function albaUntil(start) {
        while (k < said.length && (start === null || said[k].began_s < start)) node.appendChild(albaLine(said[k++]));
      }
      lines.forEach(function (line) {
        albaUntil(line.start === null || line.start === undefined ? 0 : line.start);
        const p = el('p', 'line');
        const speaker = line.speaker ? fill(words.SPEAKER_WORD, {n: String(line.speaker).replace(/^S/, '')}) : '';
        p.appendChild(el('span', 'speaker', speaker));
        p.appendChild(document.createTextNode(line.text));
        node.appendChild(p);
      });
      albaUntil(null);
      if (state.transcript.partial) node.appendChild(el('p', 'partial', state.transcript.partial));
      node.scrollTop = node.scrollHeight;
    },
    assessment: function (state, words) {
      const node = document.getElementById('assessment');
      // Drawn again only when what it shows has changed: a press of Ask with Alba or Stop Alba is never lost because
      // the button under the mouse was drawn afresh between its press and its release (found in the walk of run 11a).
      const shown = JSON.stringify([state.background, state.passes, state.alba,
                                    window.alba ? [window.alba.asking(), window.alba.refused()] : null]);
      if (node.dataset.shown === shown) return;
      node.dataset.shown = shown;
      // The keyboard's place is kept: a button of hers that held the focus has it again when drawn afresh.
      const held = node.contains(document.activeElement) && document.activeElement.dataset ? document.activeElement.dataset.key : null;
      clear(node);
      const panel = state.passes.assessment;
      if (state.background) node.appendChild(el('p', 'mark background', words.EARLIER_NOTES_IN_USE));   // 8.5
      if (panel.failure) node.appendChild(el('p', 'failed', fill(words.PASS_FAILED, {reason: panel.failure})));
      if (panel.from_earlier) node.appendChild(el('p', 'mark', words.FROM_EARLIER_PASS));
      if (!panel.n && !panel.failure) { node.appendChild(el('p', 'mark', state.passes.running ? words.PASS_RUNNING : words.LISTENING)); return; }
      node.appendChild(list(words.DIFFERENTIALS, panel.differentials, words, function (d) {
        return d.condition + ' (' + d.likelihood + '): ' + d.rationale; }));
      markRed(node, panel, state.passes.alarm, words);
      const questions = list(words.QUESTIONS, panel.questions, words, function (q) { return q; });
      node.appendChild(questions);
      albaMarks(questions, state);
      node.appendChild(list(words.SIGNS, panel.signs, words, function (s) { return s; }));
      if (held) {
        const again = Array.from(node.querySelectorAll('button[data-key]')).find(function (b) { return b.dataset.key === held; });
        if (again) again.focus();
      }
    },
    alarm: function (state, words) {
      const node = document.getElementById('alarm');
      clear(node);
      const alarm = state.passes.alarm;
      if (!alarm) { node.appendChild(el('p', 'mark', words.ALARM_NONE)); }
      else node.appendChild(alarmBlock(alarm, words, false));
      if (state.passes.earlier_alarms.length) {
        const earlier = el('div', 'earlier');
        earlier.appendChild(el('h3', 'mark', words.EARLIER_ALARMS));
        state.passes.earlier_alarms.forEach(function (a) { earlier.appendChild(alarmBlock(a, words, true)); });
        node.appendChild(earlier);
      }
      renderAcknowledge(state, words);
    },
    clock: function (state, words) {
      const node = document.getElementById('clock');
      node.dataset.usedAt = String(Date.now());
      node.dataset.used = String(state.used_s);
      tick(words);
    },
    speech: function (state, words) {
      const node = document.getElementById('speech-line');
      const speech = state.speech;
      // A session lost (15.13, ruling 29): said at once, with the line that the alarm has stopped listening and,
      // for a cloud choice, that a new connection is tried; when one opens, the page says that the two go on.
      if (speech.state === 'failed') node.textContent = fill(words.SPEECH_STOPPED, {reason: speech.reason || speech.failure})
        + ' ' + words.ALARM_NOT_LISTENING + (speech.trying ? ' ' + words.TRYING_AGAIN : '');
      else if (speech.state === 'open' && speech.back) node.textContent = words.CONNECTION_BACK;
      else if (speech.failure) node.textContent = fill(words.SPEECH_STOPPED, {reason: speech.failure});
      else if (speech.state === 'starting') node.textContent = words.SPEECH_STARTING;
      else if (speech.state === 'open') node.textContent = words.LISTENING;
      else node.textContent = '';
      // Ruling 35: the owner's sentence, drawn by the page itself, shown once the worker has said it runs on the processor.
      const processor = document.getElementById('processor-sentence');
      if (processor) processor.hidden = !state.processor;
    },
    spinner: function (state) {
      document.getElementById('spinner').hidden = !state.spinning;
    },
  };

  // Alba's press on each question the app found fit to speak, Asked, or Stop Alba where she speaks (15.15, rulings
  // 5 and 9; R14, R15): drawn from the app's state; the sound and what a press sends are live.js's.
  let albaWords = null;
  // A press of her buttons is heard on the panel, which is never drawn again, and paired from press to release by the
  // question's words: the browser fires no click when the element pressed is drawn afresh before the release, and a
  // pass can land in between (found in the walk of run 11a). The keyboard's press comes as a click with no count.
  let pressedKey = null;
  function albaPress(button) {
    if (button.classList.contains('stop-alba')) window.alba.stopPressed();
    else window.alba.press(Number(button.dataset.pass), Number(button.dataset.place));
  }
  function albaListen(panel) {
    if (panel.dataset.albaListens) return;
    panel.dataset.albaListens = '1';
    const target = function (event) { const b = event.target.closest && event.target.closest('button.ask-alba, button.stop-alba'); return b && !b.disabled ? b : null; };
    panel.addEventListener('pointerdown', function (event) { const b = target(event); pressedKey = b ? b.dataset.key : null; });
    panel.addEventListener('pointerup', function (event) {
      const b = target(event);
      if (b && pressedKey !== null && b.dataset.key === pressedKey) albaPress(b);
      pressedKey = null;
    });
    panel.addEventListener('click', function (event) { const b = target(event); if (b && event.detail === 0) albaPress(b); });
  }
  function albaMarks(wrap, state) {
    const alba = state.alba;
    if (!alba || !window.alba || alba.pass !== state.passes.assessment.n) return;
    if (!albaWords) albaWords = JSON.parse(document.getElementById('alba-words').textContent);
    albaListen(document.getElementById('assessment'));
    const speaking = alba.speaking;
    if (speaking && speaking.stop_asked) window.alba.stopAsked(speaking.span);
    const items = wrap.querySelectorAll('li');
    // Stop Alba stands while she speaks: on her question where the panel shown now holds it, else by itself (R15).
    const stopAt = speaking && speaking.speaking ? speaking.place_now : undefined;
    function stopButton() {
      const stop = el('button', 'stop-alba', albaWords.STOP_ALBA);
      stop.type = 'button';
      stop.id = 'stop-alba';
      stop.dataset.key = 'stop';
      return stop;
    }
    if (stopAt === null || (stopAt !== undefined && !items[stopAt])) {
      const alone = el('p', 'alba-speaking');
      alone.appendChild(stopButton());
      wrap.insertBefore(alone, wrap.querySelector('ul'));
    }
    let offered = false;
    alba.questions.forEach(function (q, place) {
      const li = items[place];
      if (!li) return;
      if (stopAt === place) { li.appendChild(stopButton()); return; }
      if (q.asked) { li.appendChild(el('span', 'asked', albaWords.ASKED)); return; }
      if (!q.fit) return;
      offered = true;
      const button = el('button', 'ask-alba', albaWords.ASK_WITH_ALBA);
      button.type = 'button';
      button.dataset.key = 'ask ' + li.textContent;
      button.dataset.pass = String(alba.pass);
      button.dataset.place = String(place);
      button.disabled = Boolean(alba.off) || window.alba.asking();
      if (alba.off) button.title = alba.off;
      li.appendChild(button);
    });
    if (offered && alba.off) wrap.appendChild(el('p', 'mark alba-off', alba.off));
    if (window.alba.refused()) wrap.appendChild(el('p', 'failed alba-refused', window.alba.refused()));
  }

  function albaLine(entry) {
    if (!albaWords) albaWords = JSON.parse(document.getElementById('alba-words').textContent);
    const p = el('p', 'alba-said');
    p.appendChild(el('span', 'alba-name', entry.label));
    p.appendChild(document.createTextNode(' ' + entry.words));
    if (entry.mark) p.appendChild(el('span', 'mark', ' ' + entry.mark));      // a part that did not play to its end
    return p;
  }

  // The red mark (15.11 ruling 9): the names the app matched are marked and
  // become a press that shows the alarm's reasoning and actions.
  function markRed(node, panel, alarm, words) {
    const marked = panel.marked || [];
    if (!marked.length || !alarm) return;
    node.querySelectorAll('li').forEach(function (li) {
      const name = marked.find(function (m) { return li.textContent.indexOf(m + ' (') === 0; });
      if (!name) return;
      li.classList.add('red');
      const button = el('button', 'red-name', words.ALARM_NAMED);
      button.type = 'button';
      button.addEventListener('click', function () { if (window.alarmDialog) window.alarmDialog.show(alarm.reasoning, alarm.actions, words); });
      li.appendChild(button);
    });
  }

  function alarmBlock(alarm, words, earlier) {
    const block = el('div', earlier ? 'earlier-alarm' : 'current-alarm');
    if (alarm.state === 'fired') {
      block.appendChild(el('p', 'alarm-fired', words.ALARM_FIRED));
      const ul = el('ul', 'panel-list');
      alarm.actions.forEach(function (a) { ul.appendChild(el('li', null, a.action + ': ' + a.reason)); });
      block.appendChild(ul);
    } else if (alarm.state === 'no_action') {
      block.appendChild(el('p', 'alarm-no-action', words.ALARM_NO_ACTION));
    } else if (alarm.state === 'not_judged') {
      block.appendChild(el('p', 'alarm-not-judged', fill(words.ALARM_NOT_JUDGED, {reason: alarm.reason})));
    } else {
      block.appendChild(el('p', 'mark', alarm.arranged ? words.ALARM_ARRANGED : words.ALARM_NONE));
    }
    if (alarm.reasoning && alarm.state !== 'quiet') {
      const details = el('details');
      details.appendChild(el('summary', null, words.SHOW_REASONING));
      details.appendChild(el('p', null, alarm.reasoning));
      block.appendChild(details);
    }
    if (alarm.key && alarm.acknowledged) block.appendChild(el('p', 'acknowledged', words.ACKNOWLEDGED));
    return block;
  }

  function renderAcknowledge(state, words) {
    // The acknowledgement lives in the fixed zone, beside Stop (R15; R29).
    const zone = document.getElementById('acknowledge');
    clear(zone);
    const alarm = state.passes.alarm;
    if (!alarm || !alarm.key || alarm.acknowledged) return;
    const button = el('button', null, words.ACKNOWLEDGE);
    button.type = 'button';
    button.id = 'acknowledge-alarm';
    button.addEventListener('click', function () { if (window.liveSend) window.liveSend({type: 'acknowledge', key: alarm.key}); });
    zone.appendChild(button);
  }

  function tick(words) {
    const node = document.getElementById('clock');
    if (!node || !node.dataset.usedAt) return;
    const used = Number(node.dataset.used) + (Date.now() - Number(node.dataset.usedAt)) / 1000;
    const intended = Number(node.dataset.intended) * 60;
    const over = used >= intended;          // the one compare the page makes (ruling 10)
    node.className = 'clock' + (over ? ' over' : '');
    node.textContent = fill(words.CLOCK_USED, {used: plain(used), intended: plain(intended)}) + (over ? ' ' + words.CLOCK_OVER : '');
  }
  function plain(seconds) {
    const m = Math.floor(seconds / 60), s = Math.floor(seconds % 60);
    return m + ':' + (s < 10 ? '0' : '') + s;
  }

  let clockWords = null;
  setInterval(function () { if (clockWords) tick(clockWords); }, 1000);

  window.panels = {
    render: function (state, words) {
      clockWords = words;
      Object.keys(handlers).forEach(function (name) { handlers[name](state, words); });
    },
  };
})();

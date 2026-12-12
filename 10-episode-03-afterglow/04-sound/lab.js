'use strict';
(() => {
  const $ = id => document.getElementById(id);
  const RATE = 48000, FPS = 24, STEP = RATE / FPS, COUNT = 96, LENGTH = STEP * COUNT;
  const CONTACT = 48, DELAY = 12, RELEASE = 0.80;
  // Both bundled WAV files contain a 44-byte header and mono, little-endian PCM16.
  function readClip(encoded) {
    const bytes = Uint8Array.from(atob(encoded), c => c.charCodeAt(0));
    const pcm = new DataView(bytes.buffer, 44);
    return Float32Array.from({length:pcm.byteLength/2}, (_,i) => pcm.getInt16(i*2,true)/32768);
  }
  const original = readClip(CLIPS.plucks), hit = readClip(CLIPS.hit);
  let plucks = original, track, frame = 0, impact = false, enabled = false;
  const raw = new Float64Array(COUNT), env = new Float64Array(COUNT);
  let active = null, ac, scheduled, buffer, generation = 0, tick;
  let fileTicket = 0;
  const soundFrame = () => CONTACT + (enabled ? 0 : DELAY);
  // Measure root-mean-square amplitude in non-overlapping 1/24-second windows.
  function analyze() {
    track = plucks;
    if (impact) {
      track = new Float32Array(LENGTH);
      track.set(hit, soundFrame() * STEP);
    }
    for (let f = 0; f < COUNT; f++) {
      let power = 0;
      for (let i = f*STEP; i < (f+1)*STEP; i++) power += track[i]*track[i];
      raw[f] = Math.sqrt(power / STEP);
    }
    const peak = Math.max(...raw) || 1; // Silence stays at zero.
    let previous = 0;
    for (let f = 0; f < COUNT; f++) {
      raw[f] /= peak;
      previous = env[f] = Math.max(raw[f], RELEASE * previous);
    }
    buffer = null;
  }

  const wave = $('track').getContext('2d');
  function drawWave() {
    const w = wave.canvas.width, h = wave.canvas.height, step = w / COUNT, mid = h / 2;
    const source = impact ? raw : env;
    wave.clearRect(0,0,w,h);
    wave.fillStyle = '#445265';
    wave.fillRect(0,mid-1,w,2);
    for (let i=0; i<COUNT; i++) {
      const height = Math.max(3,source[i]*.92*h);
      wave.fillStyle = (impact && raw[i]>0 || i === frame) ? '#ffbf79' : i < frame ? '#b7d4ec' : '#587493';
      wave.fillRect(i*step+2,mid-height/2,step-4,height);
    }
    if (impact) {
      wave.fillStyle = '#f4f7ff';
      wave.fillRect(CONTACT*step-3,0,4,h);
    }
    const pos = (frame+.5)*step;
    wave.fillStyle = '#ffbf79';
    wave.fillRect(pos-2,0,4,h);
    wave.beginPath();wave.moveTo(pos-11,0);wave.lineTo(pos+11,0);wave.lineTo(pos,12);wave.fill();
  }
  function paint(f) {
    frame = Math.max(0,Math.min(COUNT-1,f));
    $('scrub').value = frame;
    $('frame').textContent = String(frame).padStart(2,'0');
    const drive = enabled && !impact ? env[frame] : 0;
    $('env').textContent = env[frame].toFixed(2);
    $('drive').textContent = drive.toFixed(2);
    $('onset').textContent = soundFrame();
    $('scrub').setAttribute('aria-valuetext', 'Frame '+frame+' of 0 to 95');
    drawWave();
    Studio.render(impact, frame, drive, !!active);
  }
  function showPlaying(running) {
    $('play').querySelector('span').textContent = running ? 'Pause' : 'Play';
    $('glyph').setAttribute('d',running?'M8 5V19 M16 5V19':'M6 4L19 12L6 20Z');
  }
  function stop() {
    ++generation;
    cancelAnimationFrame(tick);
    if (active) {active.stop();active.disconnect();active = null;}
    showPlaying(false);
  }
  function seek(f) {stop();paint(f);}
  async function play(from) {
    stop();
    const id = generation;
    try {
      ac ??= new AudioContext({latencyHint:'interactive'});
      await ac.resume();
      if (generation !== id) return;
      if (!buffer) {
        buffer = ac.createBuffer(1,LENGTH,RATE);
        buffer.copyToChannel(track,0);
      }
      active = ac.createBufferSource();
      active.buffer = buffer;
      active.connect(ac.destination);
      paint(from);
      showPlaying(true);
      scheduled = ac.currentTime + 0.035;
      active.start(scheduled,from/FPS);
      const loop = () => {
        if (generation !== id) return;
        // Prefer the output clock, which reflects the audio currently reaching the device.
        const stamp = ac.getOutputTimestamp?.();
        const now = stamp?.performanceTime > 0 && stamp.contextTime > 0 ?
          stamp.contextTime + Math.max(0,performance.now()-stamp.performanceTime)/1000 :
          ac.currentTime - (ac.outputLatency || 0);
        const f = from + Math.floor(Math.max(0,now-scheduled)*FPS);
        if (f >= COUNT) {seek(COUNT-1);return;}
        if (frame !== f) paint(f);
        tick = requestAnimationFrame(loop);
      };
      tick = requestAnimationFrame(loop);
    } catch {
      stop();$('notice').textContent='Playback failed. Try a browser with Web Audio enabled.';
    }
  }
  function choose(isImpact, choice) {
    const change = impact !== isImpact;
    const resume = !!active && !change && impact && enabled !== choice;
    if (change || resume) stop();
    impact = isImpact;
    enabled = choice;
    for (const [id,on] of [['amp',!impact],['hit',impact],['a',!enabled],['b',enabled]]) {
      $(id).setAttribute('aria-pressed', String(on));
    }
    $('a').textContent = impact ? '12 frames late' : 'Drive off';
    $('b').textContent = impact ? 'In sync' : 'Drive on';
    $('ampRead').hidden = $('ampTools').hidden = impact;
    $('hitRead').hidden = $('hitTools').hidden = !impact;
    $('scene').setAttribute('aria-label',impact ?
      'A tennis ball touches the string bed at frame 48' :
      'Projected blue strands responding to the selected drive level');
    $('track').setAttribute('aria-label',impact?'Relative RMS, with contact marked at frame 48':'Smoothed amplitude envelope');
    if (change || impact || !track) analyze();
    paint(change ? 0 : frame);
    if (resume) play(0);
  }
  $('amp').onclick = () => {if(impact) choose(false,false);};
  $('hit').onclick = () => {if(!impact) choose(true,false);};
  $('a').onclick = () => choose(impact,false);
  $('b').onclick = () => choose(impact,true);
  $('scrub').oninput = e => seek(Number(e.target.value));
  $('play').onclick = () => active ? seek(frame) : play(frame===COUNT-1?0:frame);
  $('replay').onclick = () => play(0);
  $('jumpHit').onclick = () => seek(CONTACT);
  $('jumpSound').onclick = () => seek(soundFrame());
  document.addEventListener('keydown', e => {
    if (e.ctrlKey || e.altKey || e.metaKey) return;
    if (e.key==='ArrowLeft' || e.key==='ArrowRight') {
      e.preventDefault();seek(frame+(e.key==='ArrowRight'?1:-1));
    }
    if (e.code==='Space' && !['BUTTON','SUMMARY','A'].includes(e.target.tagName)) {
      e.preventDefault();$('play').click();
    }
  });
  $('load').onclick = () => $('file').click();
  $('reset').onclick = () => {
    ++fileTicket;stop();plucks = original;
    $('fileLabel').textContent = 'Plucked strings';
    $('notice').textContent = '';
    $('reset').hidden = true;
    $('load').disabled = false;
    analyze();paint(0);
  };
  $('file').onchange = async e => {
    const file = e.target.files[0];
    if (!file) return;
    const token = ++fileTicket;
    e.target.value = '';
    stop();
    $('load').disabled = true;
    try {
      if (file.size > 24*1024*1024) throw new Error('Use a WAV file under 24 MB.');
      const bytes = await file.arrayBuffer();
      const header = new TextDecoder('ascii').decode(bytes.slice(0,12));
      if (!header.startsWith('RIFF') || header.slice(8,12)!=='WAVE') throw new Error('Choose a standard RIFF WAV file.');
      const mono = new Float32Array(LENGTH);
      const wav = new DataView(bytes);
      // Read our canonical PCM format exactly. Browser decoders can change rounding by one unit.
      if (bytes.byteLength>=44 && wav.getUint32(12)===0x666d7420 &&
          wav.getUint32(16,true)===16 && wav.getUint16(20,true)===1 &&
          wav.getUint16(22,true)===1 && wav.getUint32(24,true)===RATE &&
          wav.getUint16(34,true)===16 && wav.getUint32(36)===0x64617461 &&
          wav.getUint32(40,true)===bytes.byteLength-44 && !(bytes.byteLength%2)) {
        for(let i=0;i<Math.min((bytes.byteLength-44)/2,LENGTH);i++) mono[i] = wav.getInt16(44+i*2,true)/32768;
      } else {
        const decoder = new OfflineAudioContext(1,LENGTH,RATE);
        const decoded = await decoder.decodeAudioData(bytes);
        for (let ch=0;ch<decoded.numberOfChannels;ch++) {
          const data = decoded.getChannelData(ch);
          for (let i=0;i<Math.min(data.length,LENGTH);i++) mono[i] += data[i]/decoded.numberOfChannels;
        }
      }
      if (token!==fileTicket) return;
      let high = 1;
      for (let i=0;i<LENGTH;i++) {
        if(!Number.isFinite(mono[i])) throw new Error('The file has invalid samples.');
        high = Math.max(high,Math.abs(mono[i]));
      }
      for (let i=0;i<LENGTH;i++) mono[i] = Math.min(32767,Math.round(mono[i]/high*32768))/32768;
      plucks = mono;
      $('fileLabel').textContent = file.name;
      $('reset').hidden = false;
      $('notice').textContent = 'Loaded for Amplitude. Four seconds, mono at 48 kHz.';
      if (!impact) {stop();analyze();paint(0);}
    } catch(err) {
      if (token===fileTicket) $('notice').textContent = err.name==='Error'?err.message:'Could not decode this WAV. Try PCM16.';
    } finally {if (token===fileTicket) $('load').disabled = false;}
  };
  $('save').onclick = () => {
    const bytes = new ArrayBuffer(44+LENGTH*2), dv = new DataView(bytes);
    const text = (i,s) => [...s].forEach((c,n)=>dv.setUint8(i+n,c.charCodeAt(0)));
    text(0,'RIFF');dv.setUint32(4,bytes.byteLength-8,true);text(8,'WAVEfmt ');
    dv.setUint32(16,16,true);dv.setUint16(20,1,true);dv.setUint16(22,1,true);
    dv.setUint32(24,RATE,true);dv.setUint32(28,2*RATE,true);dv.setUint16(32,2,true);dv.setUint16(34,16,true);
    text(36,'data');dv.setUint32(40,LENGTH*2,true);
    for(let i=0;i<LENGTH;i++) dv.setInt16(44+2*i,Math.round(track[i]*32768),true);
    const link = document.createElement('a');
    link.download = (impact ? (enabled?'sync':'late') : (plucks === original ? 'plucks' : 'custom'))+'.wav';
    link.href = URL.createObjectURL(new Blob([bytes],{type:'audio/wav'}));
    link.click();
    setTimeout(()=>URL.revokeObjectURL(link.href),30000);
  };
  choose(false,false);
})();

/* 마이크 소리를 0.25초 묶음으로 보내는 녹음 처리기 */
class RecProc extends AudioWorkletProcessor {
  constructor(opts) {
    super();
    this.ch = (opts && opts.processorOptions && opts.processorOptions.channels) || 1;
    this.size = Math.round(sampleRate / 4);
    this.buf = []; for (let c = 0; c < this.ch; c++) this.buf.push(new Float32Array(this.size));
    this.n = 0; this.on = false;
    this.port.onmessage = (e) => { if (e.data === 'on') this.on = true; else if (e.data === 'off') this.on = false; else if (e.data === 'flush') this.flush(); };
  }
  flush() {
    if (!this.n) { this.port.postMessage({ end: true }); return; }
    const out = this.buf.map((b) => b.slice(0, this.n));
    this.port.postMessage({ pcm: out, end: true }, out.map((x) => x.buffer));
    this.n = 0;
  }
  process(inputs) {
    const inp = inputs[0];
    if (!this.on || !inp || !inp.length) return true;
    const len = inp[0].length;
    for (let i = 0; i < len; i++) {
      for (let c = 0; c < this.ch; c++) { const src = inp[c] || inp[0]; this.buf[c][this.n] = src[i]; }
      this.n++;
      if (this.n === this.size) {
        const out = this.buf.map((b) => b.slice(0));
        this.port.postMessage({ pcm: out }, out.map((x) => x.buffer));
        this.n = 0;
      }
    }
    return true;
  }
}
registerProcessor('rec-proc', RecProc);

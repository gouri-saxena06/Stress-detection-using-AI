const entry = document.getElementById('entry');
const charcount = document.getElementById('charcount');
const analyzeBtn = document.getElementById('analyzeBtn');
const result = document.getElementById('result');
const errorMsg = document.getElementById('errorMsg');
const gaugeFill = document.getElementById('gaugeFill');
const gaugePct = document.getElementById('gaugePct');
const gaugeLevel = document.getElementById('gaugeLevel');
const levelHeading = document.getElementById('levelHeading');
const levelDesc = document.getElementById('levelDesc');
const indicatorsEl = document.getElementById('indicators');

const CIRCUMFERENCE = 2 * Math.PI * 70; // matches r=70 in SVG

const LEVEL_INFO = {
  Low: {
    color: '#3f7566',
    soft: '#cfe3da',
    heading: 'Sounds pretty steady',
    desc: 'The language here reads as calm and settled. Not much sign of strain in this entry.',
  },
  Moderate: {
    color: '#c98a3a',
    soft: '#f0dcb8',
    heading: 'Some strain coming through',
    desc: 'There are a few signs of pressure or worry in here. Worth keeping an eye on, maybe carve out a proper break.',
  },
  High: {
    color: '#c25a45',
    soft: '#f0d0c6',
    heading: 'This reads as pretty stressed',
    desc: 'The language shows strong signs of overwhelm or anxiety. If this reflects how you\'ve been feeling for a while, it might help to talk to someone you trust.',
  },
};

entry.addEventListener('input', () => {
  charcount.textContent = `${entry.value.length} / 4000`;
});

analyzeBtn.addEventListener('click', analyze);
entry.addEventListener('keydown', (e) => {
  if ((e.metaKey || e.ctrlKey) && e.key === 'Enter') analyze();
});

async function analyze() {
  const text = entry.value.trim();
  errorMsg.classList.add('hidden');

  if (!text) {
    errorMsg.textContent = 'Please write a bit about what\'s going on first.';
    errorMsg.classList.remove('hidden');
    return;
  }

  analyzeBtn.disabled = true;
  analyzeBtn.textContent = 'Analyzing…';

  try {
    const res = await fetch('/api/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text }),
    });
    const data = await res.json();

    if (!res.ok) {
      throw new Error(data.error || 'Something went wrong.');
    }

    renderResult(data);
  } catch (err) {
    errorMsg.textContent = err.message;
    errorMsg.classList.remove('hidden');
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.textContent = 'Analyze';
  }
}

function renderResult(data) {
  const info = LEVEL_INFO[data.level];
  const pct = data.stress_probability;

  const offset = CIRCUMFERENCE - (pct / 100) * CIRCUMFERENCE;
  gaugeFill.style.stroke = info.color;
  gaugeFill.style.strokeDashoffset = CIRCUMFERENCE;
  requestAnimationFrame(() => {
    gaugeFill.style.strokeDashoffset = offset;
  });

  gaugePct.textContent = `${pct}%`;
  gaugeLevel.textContent = data.level;
  levelHeading.textContent = info.heading;
  levelHeading.style.color = info.color;
  levelDesc.textContent = info.desc;

  indicatorsEl.innerHTML = '';
  if (data.indicators.length) {
    data.indicators.forEach((word) => {
      const chip = document.createElement('span');
      chip.className = 'chip';
      chip.textContent = word;
      chip.style.background = info.soft;
      chip.style.color = info.color;
      indicatorsEl.appendChild(chip);
    });
  } else {
    const chip = document.createElement('span');
    chip.className = 'chip';
    chip.textContent = 'no explicit stress language detected';
    indicatorsEl.appendChild(chip);
  }

  result.classList.remove('hidden');
}

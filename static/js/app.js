const originalText = document.getElementById('originalText');
const submittedText = document.getElementById('submittedText');
const originalFile = document.getElementById('originalFile');
const submittedFile = document.getElementById('submittedFile');
const analyzeBtn = document.getElementById('analyzeBtn');
const sampleBtn = document.getElementById('sampleBtn');
const shingleSize = document.getElementById('shingleSize');
const shingleValue = document.getElementById('shingleValue');

shingleSize.addEventListener('input', () => shingleValue.textContent = shingleSize.value);

sampleBtn.addEventListener('click', () => {
  originalText.value = `Data structures are used to organize and store data efficiently. Algorithms are step by step procedures used to solve computational problems. String matching algorithms help in finding patterns inside large text. Plagiarism detection is important in academic institutions. KMP algorithm improves pattern searching by avoiding unnecessary comparisons. Rabin Karp uses hashing to compare patterns efficiently.`;
  submittedText.value = `Data structures are used to organize and store data efficiently. String matching algorithms help in finding patterns inside large text. Students use algorithms to solve problems in computer science. Plagiarism detection helps colleges maintain academic honesty. Rabin Karp uses hashing to compare patterns efficiently.`;
});

function setLoading(isLoading) {
  analyzeBtn.disabled = isLoading;
  analyzeBtn.textContent = isLoading ? 'Analyzing...' : 'Analyze Plagiarism';
}

function renderResult(data) {
  document.getElementById('results').classList.remove('hidden');
  document.getElementById('details').classList.remove('hidden');
  document.getElementById('finalScore').textContent = `${data.final_score}%`;
  document.getElementById('heroScore').textContent = `${data.final_score}%`;
  document.getElementById('riskBadge').textContent = `${data.risk} Risk`;
  document.getElementById('exactScore').textContent = `${data.exact_score}%`;
  document.getElementById('shingleScore').textContent = `${data.shingle_score}%`;
  document.getElementById('matchedWords').textContent = data.matched_word_count;
  document.getElementById('highlightedText').innerHTML = data.highlighted_text || 'No highlighted text available.';

  const matches = document.getElementById('matches');
  if (!data.matches.length) {
    matches.innerHTML = '<p class="muted">No exact copied sentence found.</p>';
  } else {
    matches.innerHTML = data.matches.map((item, index) => `
      <div class="match-item">
        <strong>#${index + 1} · ${item.algorithm}</strong>
        <p>${item.text}</p>
        <small>${item.words} words matched</small>
      </div>
    `).join('');
  }

  document.getElementById('downloadLink').href = `/download-report?path=${encodeURIComponent(data.report_path)}`;
}

analyzeBtn.addEventListener('click', async () => {
  const formData = new FormData();
  formData.append('original_text', originalText.value);
  formData.append('submitted_text', submittedText.value);
  formData.append('shingle_size', shingleSize.value);
  if (originalFile.files[0]) formData.append('original_file', originalFile.files[0]);
  if (submittedFile.files[0]) formData.append('submitted_file', submittedFile.files[0]);

  setLoading(true);
  try {
    const response = await fetch('/analyze', { method: 'POST', body: formData });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Analysis failed');
    renderResult(data);
  } catch (error) {
    alert(error.message);
  } finally {
    setLoading(false);
  }
});

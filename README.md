# Plagiarism Detector Using String Matching Algorithms

A full web-based DSA project that detects plagiarism between two documents using classic string matching algorithms and text similarity techniques.

## Project Objective

This project compares an original document and a submitted document, detects copied text, calculates plagiarism percentage, highlights matched content, and generates a downloadable report.

## Features

- Modern responsive frontend UI
- Paste text or upload `.txt` files
- Flask backend API
- Naive string matching
- KMP algorithm
- Rabin-Karp algorithm
- Hashing and rolling hash
- Sliding window shingling
- Jaccard similarity score
- Matched phrase extraction
- Highlighted copied content
- Downloadable plagiarism report
- GitHub-ready structure

## DSA Concepts Used

| Concept | Usage |
|---|---|
| String Matching | Find copied sentences and patterns |
| KMP Algorithm | Efficient exact pattern search |
| LPS Array | Avoid repeated comparisons in KMP |
| Rabin-Karp | Hash-based pattern matching |
| Hashing | Compare text fingerprints |
| Sliding Window | Generate word shingles |
| Set | Store unique shingles |
| Jaccard Similarity | Calculate similarity percentage |
| File Handling | Read uploaded documents and save reports |

## Architecture

```text
Frontend UI
    ↓
Flask API
    ↓
Text Preprocessing
    ↓
Sentence Splitting + Tokenization
    ↓
Naive Search + KMP + Rabin-Karp
    ↓
Shingling + Jaccard Similarity
    ↓
Plagiarism Score + Highlighted Matches
    ↓
Downloadable Report
```

## Folder Structure

```text
Plagiarism-Detector-Web/
│
├── app/
│   ├── algorithms.py
│   ├── detector.py
│   ├── preprocessing.py
│   └── report.py
│
├── documents/
│   ├── original.txt
│   └── submitted.txt
│
├── outputs/
├── static/
│   ├── css/style.css
│   └── js/app.js
│
├── templates/
│   └── index.html
│
├── docs/
├── images/
├── reports/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### Windows

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

Open the app in your browser:

```text
http://127.0.0.1:5000
```

## How to Use

1. Paste the original document or upload a `.txt` file.
2. Paste the submitted document or upload a `.txt` file.
3. Choose shingle size.
4. Click **Analyze Plagiarism**.
5. View plagiarism score, matched content, and highlighted copied text.
6. Download the generated report.

## Sample Output

```text
Final Plagiarism Score: 57.14%
Risk Level: Moderate
Exact Sentence Score: 52.38%
Shingling Similarity: 57.14%
Matched Words: 22
```

## Algorithm Explanation

### KMP Algorithm

KMP searches a pattern in text using the LPS array. It avoids rechecking characters that are already matched.

Time complexity:

```text
O(n + m)
```

### Rabin-Karp Algorithm

Rabin-Karp uses rolling hash values to compare the pattern with each text window.

Average time complexity:

```text
O(n + m)
```

### Shingling

Shingling breaks documents into small word groups. The app compares these groups using Jaccard similarity.

Example 5-word shingle:

```text
string matching algorithms help in
```

## Screenshots to Add

Add screenshots in the `images/` folder:

- Home page
- Text input section
- Analysis result
- Highlighted plagiarism section
- Downloaded report

## GitHub Upload Commands

```bash
git init
git add .
git commit -m "Initial commit: web plagiarism detector using string matching"
git branch -M main
git remote add origin https://github.com/your-username/Plagiarism-Detector-Web.git
git push -u origin main
```

## Recommended Repository Details

Repository name:

```text
Plagiarism-Detector-Web
```

Description:

```text
A web-based DSA plagiarism detector using KMP, Rabin-Karp, hashing, shingling, and Flask.
```

Topics:

```text
python flask dsa string-matching kmp-algorithm rabin-karp hashing plagiarism-detector text-processing web-app
```

## Future Enhancements

- PDF and DOCX support
- User login system
- Admin dashboard
- MinHash and LSH
- Semantic similarity using NLP
- Export report as PDF
- Database history
- Side-by-side document comparison

## Author

Dharani Dharan

# PDF 텍스트 추출 프로젝트 - 전체 리포트

이 문서는 ScribeNote 프로젝트에서 추출된 모든 PDF 문서의 요약입니다.

## 프로젝트 개요

이 프로젝트는 `repository/pdf` 폴더에 있는 PDF 파일들에서 텍스트를 추출하고, Markdown 형식의 리포트를 생성합니다.

## 처리된 문서 목록

### 1. Attention Is All You Need (1706.03762v7)
- **파일명**: `Attention Is All You Need-1706.03762v7.pdf`
- **상태**: ✓ 처리 완료
- **리포트**: [상세 리포트](./Attention%20Is%20All%20You%20Need-1706.03762v7.md)

**주요 내용**: Transformer 아키텍처를 제안한 논문. 순환 신경망이나 합성곱 없이 attention 메커니즘만으로 구성된 새로운 네트워크 아키텍처를 제시합니다.

---

### 2. Efficient Estimation of Word Representations in Vector Space (1301.3781v3)
- **파일명**: `Efficient Estimation of Word Representations in-1301.3781v3.pdf`
- **상태**: ✓ 처리 완료
- **리포트**: [상세 리포트](./Efficient%20Estimation%20of%20Word%20Representations%20in-1301.3781v3.md)

**주요 내용**: 단어 표현을 벡터 공간에서 효율적으로 추정하는 방법에 대한 논문입니다.

---

### 3. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2005.11401v4)
- **파일명**: `Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks-2005.11401v4.pdf`
- **상태**: ✓ 처리 완료
- **리포트**: [상세 리포트](./Retrieval-Augmented%20Generation%20for%20Knowledge-Intensive%20NLP%20Tasks-2005.11401v4.md)

**주요 내용**: 지식 집약적인 NLP 작업을 위한 검색 증강 생성(RAG) 방법론에 대한 논문입니다.

---

### 4. Training language models to follow instructions with human feedback (2203.02155v1)
- **파일명**: `Training language models to follow instructions-2203.02155v1.pdf`
- **상태**: ✓ 처리 완료
- **리포트**: [상세 리포트](./Training%20language%20models%20to%20follow%20instructions-2203.02155v1.md)

**주요 내용**: 인간의 피드백을 통해 언어 모델이 지시를 따르도록 훈련하는 방법에 대한 논문입니다.

---

### 5. Universal Language Model Fine-tuning for Text Classification (1801.06146v5)
- **파일명**: `Universal Language Model Fine-tuning for Text Classification-1801.06146v5.pdf`
- **상태**: ✓ 처리 완료
- **리포트**: [상세 리포트](./Universal%20Language%20Model%20Fine-tuning%20for%20Text%20Classification-1801.06146v5.md)

**주요 내용**: 텍스트 분류를 위한 범용 언어 모델 파인튜닝 방법에 대한 논문입니다.

---

## 통계

- **총 처리된 PDF 파일**: 5개
- **성공적으로 추출된 파일**: 5개
- **생성된 리포트**: 5개
- **처리 성공률**: 100%

## 폴더 구조

```
ScribeNote/
├── repository/
│   ├── pdf/                    # 원본 PDF 파일들
│   ├── extracted_text/         # 추출된 텍스트 파일들 (.txt)
│   └── report/                 # 생성된 Markdown 리포트들
│       ├── SUMMARY.md          # 이 파일 (전체 요약)
│       └── [각 논문별 리포트].md
├── extract_pdf_text.py         # PDF 텍스트 추출 스크립트
├── report/
│   └── create_markdown_reports.py  # Markdown 리포트 생성 스크립트
├── requirements.txt            # 필요한 Python 패키지
└── README.md                   # 프로젝트 설명서
```

## 사용 방법

### 1. PDF 텍스트 추출
```bash
python extract_pdf_text.py
```

### 2. Markdown 리포트 생성
```bash
python report/create_markdown_reports.py
```

## 기술 스택

- **Python 3.x**
- **pdfplumber**: PDF 텍스트 추출 라이브러리
- **Markdown**: 리포트 형식

## 생성 일시

이 리포트는 자동으로 생성되었습니다.

---

*ScribeNote 프로젝트 - PDF 텍스트 추출 및 리포트 생성 시스템*


# PDF 텍스트 추출 프로그램

`repository/pdf` 폴더에 있는 모든 PDF 파일에서 텍스트를 추출하는 프로그램입니다.

## 설치 방법

1. 필요한 패키지 설치:
```bash
pip install -r requirements.txt
```

또는 직접 설치:
```bash
pip install pdfplumber
```

## 사용 방법

```bash
python extract_pdf_text.py
```

## 동작 방식

1. `repository/pdf` 폴더에서 모든 PDF 파일을 찾습니다
2. 각 PDF 파일의 모든 페이지에서 텍스트를 추출합니다
3. 추출된 텍스트를 `repository/extracted_text` 폴더에 `.txt` 파일로 저장합니다
4. 파일명은 원본 PDF 파일명과 동일하게 저장됩니다

## 출력

- 추출된 텍스트 파일은 `repository/extracted_text/` 폴더에 저장됩니다
- 각 PDF 파일마다 하나의 텍스트 파일이 생성됩니다
- 파일명 형식: `원본파일명.txt`


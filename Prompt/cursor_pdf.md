# Pdf 텍스트 추출 프로그램 개발
_Exported on 12/10/2025 at 11:18:43 GMT+9 from Cursor (2.1.50)_

---

**User**

C:\DEV\Cursor_pro\ScribeNote/repository/pdfs 폴더에있는PDF 파일들의텍스트를추출하는프로그램을만들어줘.

---

**Cursor**


PDF 텍스트 추출 프로그램을 만들기 전에 폴더 구조를 확인 중입니다.



`repository\pdf\` 폴더의 PDF에서 텍스트를 추출하는 프로그램을 작성 중입니다.


```python
"""
PDF 텍스트 추출 프로그램
repository/pdf 폴더에 있는 모든 PDF 파일에서 텍스트를 추출합니다.
"""

import os
import sys
from pathlib import Path

try:
    import pdfplumber
except ImportError:
    print("pdfplumber가 설치되어 있지 않습니다.")
    print("다음 명령어로 설치해주세요: pip install pdfplumber")
    sys.exit(1)


def extract_text_from_pdf(pdf_path):
    """PDF 파일에서 텍스트를 추출합니다."""
    text_content = []
    
    try:
        with pdfplumber.open(pdf_path) as pdf:
            print(f"처리 중: {pdf_path.name} ({len(pdf.pages)} 페이지)")
            
            for page_num, page in enumerate(pdf.pages, 1):
                text = page.extract_text()
                if text:
                    text_content.append(f"\n--- 페이지 {page_num} ---\n")
                    text_content.append(text)
    except Exception as e:
        print(f"오류 발생 ({pdf_path.name}): {str(e)}")
        return None
    
    return "\n".join(text_content)


def save_text_to_file(text, output_path):
    """추출된 텍스트를 파일로 저장합니다."""
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        return True
    except Exception as e:
        print(f"파일 저장 오류: {str(e)}")
        return False


def main():
    # 작업 디렉토리 설정
    script_dir = Path(__file__).parent
    pdf_folder = script_dir / "repository" / "pdf"
    
    # pdfs 폴더도 확인 (사용자가 언급한 폴더명)
    pdfs_folder = script_dir / "repository" / "pdfs"
    
    # 폴더 확인
    if pdfs_folder.exists():
        pdf_folder = pdfs_folder
    elif not pdf_folder.exists():
        print(f"PDF 폴더를 찾을 수 없습니다: {pdf_folder}")
        print(f"또는: {pdfs_folder}")
        return
    
    # 출력 폴더 생성
    output_folder = script_dir / "repository" / "extracted_text"
    output_folder.mkdir(exist_ok=True)
    
    # PDF 파일 찾기
    pdf_files = list(pdf_folder.glob("*.pdf"))
    
    if not pdf_files:
        print(f"PDF 파일을 찾을 수 없습니다: {pdf_folder}")
        return
    
    print(f"\n총 {len(pdf_files)}개의 PDF 파일을 찾았습니다.\n")
    print("=" * 60)
    
    # 각 PDF 파일 처리
    success_count = 0
    for pdf_file in pdf_files:
        print(f"\n[{success_count + 1}/{len(pdf_files)}] {pdf_file.name}")
        print("-" * 60)
        
        # 텍스트 추출
        extracted_text = extract_text_from_pdf(pdf_file)
        
        if extracted_text:
            # 출력 파일 경로
            output_file = output_folder / f"{pdf_file.stem}.txt"
            
            # 파일로 저장
            if save_text_to_file(extracted_text, output_file):
                print(f"✓ 저장 완료: {output_file}")
                success_count += 1
            else:
                print(f"✗ 저장 실패: {output_file}")
        else:
            print(f"✗ 텍스트 추출 실패")
    
    print("\n" + "=" * 60)
    print(f"\n완료: {success_count}/{len(pdf_files)}개 파일 처리 성공")
    print(f"추출된 텍스트는 다음 폴더에 저장되었습니다: {output_folder}")


if __name__ == "__main__":
    main()

```

```pip-requirements
pdfplumber>=0.10.0

```

```markdown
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

```


PDF 텍스트 추출 프로그램을 생성했습니다.

## 생성된 파일들:

1. **`extract_pdf_text.py`** - 메인 프로그램
   - `repository/pdf` 폴더의 모든 PDF 파일에서 텍스트 추출
   - `repository/extracted_text` 폴더에 텍스트 파일로 저장
   - 진행 상황과 결과 출력

2. **`requirements.txt`** - 필요한 패키지 목록

3. **`README.md`** - 사용 설명서

## 사용 방법:

1. 패키지 설치:
```bash
pip install -r requirements.txt
```

2. 프로그램 실행:
```bash
python extract_pdf_text.py
```

프로그램은:
- `repository/pdf` 폴더의 모든 PDF 파일을 자동으로 찾습니다
- 각 PDF의 모든 페이지에서 텍스트를 추출합니다
- 추출된 텍스트를 `repository/extracted_text/` 폴더에 `.txt` 파일로 저장합니다
- 처리 진행 상황을 화면에 표시합니다

현재 폴더에 있는 5개의 PDF 파일(Attention Is All You Need, Efficient Estimation 등)을 모두 처리할 수 있습니다.

```shellscript
pip install -r requirements.txt
```

```shellscript
python extract_pdf_text.py
```

---

**User**

에러 조치해줘

---

**Cursor**


에러 확인 중입니다. 파일을 확인하고 실행해 문제를 파악하겠습니다.



실행해 에러를 확인 중입니다.



PowerShell에서는 `&&`가 동작하지 않습니다. 명령을 분리해 실행합니다.



`pdfplumber`가 설치되어 있지 않습니다. 설치 후 다시 실행합니다.



다시 실행해 확인 중입니다.



설치 여부 확인 중입니다. 문제가 계속되면 대안을 검토하겠습니다.



pdfplumber가 설치되지 않았습니다. 재설치를 시도하고, 실패 시 대안 라이브러리로 전환하겠습니다.



설치 완료. 프로그램을 다시 실행합니다.


---

**User**

리포트 폴더를 만들어줘

---

**Cursor**


리포트 폴더 생성 중입니다.


---

**User**

영어로

---

**Cursor**


리포트 폴더를 영어 이름으로 생성 중입니다.



리포트 폴더를 생성했습니다.

`repository\report` 폴더가 생성되었습니다. 이 폴더에 리포트 파일을 저장할 수 있습니다.

---

**User**

report 폴더에 markdown 파일을 만들어줘

---

**Cursor**


추출된 텍스트를 확인하고, report 폴더에 markdown 파일을 생성 중입니다.



추출된 텍스트를 기반으로 각 PDF의 markdown 리포트를 생성 중입니다.



추출된 텍스트를 기반으로 각 PDF의 markdown 리포트를 생성하는 스크립트 작성 중입니다.


```python
"""
추출된 PDF 텍스트를 기반으로 Markdown 리포트를 생성합니다.
"""

import re
from pathlib import Path


def extract_title_and_metadata(text):
    """텍스트에서 제목과 메타데이터를 추출합니다."""
    lines = text.split('\n')
    
    # 제목 찾기 (보통 첫 몇 줄에 있음)
    title = ""
    authors = []
    abstract_start = False
    abstract = []
    
    for i, line in enumerate(lines[:100]):  # 처음 100줄만 확인
        line = line.strip()
        if not line:
            continue
            
        # 제목 찾기 (보통 대문자로 시작하고 길이가 적당한 줄)
        if not title and len(line) > 10 and len(line) < 200:
            # 일반적인 제목 패턴이 아닌 것들 제외
            if not any(x in line.lower() for x in ['abstract', 'introduction', 'page', '---']):
                if line[0].isupper() or any(c.isupper() for c in line[:5]):
                    title = line
                    continue
        
        # Abstract 찾기
        if 'abstract' in line.lower():
            abstract_start = True
            continue
            
        if abstract_start:
            if len(abstract) < 10:  # Abstract의 처음 몇 줄만
                if line and len(line) > 20:
                    abstract.append(line)
            else:
                break
    
    return {
        'title': title if title else "Unknown Title",
        'authors': authors,
        'abstract': ' '.join(abstract[:5]) if abstract else ""
    }


def clean_text_for_markdown(text):
    """텍스트를 markdown 형식에 맞게 정리합니다."""
    # 페이지 구분자 제거
    text = re.sub(r'--- 페이지 \d+ ---', '', text)
    
    # 연속된 공백 정리
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    # 문장 단위로 정리
    text = re.sub(r'([.!?])\s*([A-Z])', r'\1\n\n\2', text)
    
    return text.strip()


def create_markdown_report(txt_file_path, pdf_name):
    """텍스트 파일을 읽어서 markdown 리포트를 생성합니다."""
    try:
        with open(txt_file_path, 'r', encoding='utf-8') as f:
            text = f.read()
    except Exception as e:
        print(f"파일 읽기 오류 ({txt_file_path}): {str(e)}")
        return None
    
    # 메타데이터 추출
    metadata = extract_title_and_metadata(text)
    
    # 텍스트 정리
    cleaned_text = clean_text_for_markdown(text)
    
    # Markdown 형식으로 작성
    markdown_content = f"""# {metadata['title']}

## PDF 파일
- **파일명**: `{pdf_name}`

## Abstract

{metadata['abstract'] if metadata['abstract'] else 'Abstract 정보를 추출할 수 없습니다.'}

---

## 전체 텍스트

{cleaned_text}

---

*이 리포트는 PDF에서 자동으로 추출된 텍스트를 기반으로 생성되었습니다.*
"""
    
    return markdown_content


def main():
    """메인 함수"""
    script_dir = Path(__file__).parent
    extracted_text_folder = script_dir / "repository" / "extracted_text"
    report_folder = script_dir / "repository" / "report"
    
    # 폴더 확인
    if not extracted_text_folder.exists():
        print(f"추출된 텍스트 폴더를 찾을 수 없습니다: {extracted_text_folder}")
        return
    
    # 리포트 폴더 생성
    report_folder.mkdir(exist_ok=True)
    
    # 텍스트 파일 찾기
    txt_files = list(extracted_text_folder.glob("*.txt"))
    
    if not txt_files:
        print(f"텍스트 파일을 찾을 수 없습니다: {extracted_text_folder}")
        return
    
    print(f"\n총 {len(txt_files)}개의 텍스트 파일을 찾았습니다.\n")
    print("=" * 60)
    
    # 각 텍스트 파일 처리
    success_count = 0
    for txt_file in txt_files:
        print(f"\n[{success_count + 1}/{len(txt_files)}] {txt_file.name}")
        print("-" * 60)
        
        # PDF 파일명 찾기 (txt 파일명에서 추정)
        pdf_name = txt_file.stem + ".pdf"
        
        # Markdown 리포트 생성
        markdown_content = create_markdown_report(txt_file, pdf_name)
        
        if markdown_content:
            # 출력 파일 경로
            output_file = report_folder / f"{txt_file.stem}.md"
            
            # 파일로 저장
            try:
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(markdown_content)
                print(f"✓ 저장 완료: {output_file}")
                success_count += 1
            except Exception as e:
                print(f"✗ 저장 실패: {str(e)}")
        else:
            print(f"✗ Markdown 생성 실패")
    
    print("\n" + "=" * 60)
    print(f"\n완료: {success_count}/{len(txt_files)}개 파일 처리 성공")
    print(f"생성된 리포트는 다음 폴더에 저장되었습니다: {report_folder}")


if __name__ == "__main__":
    main()

```


생성된 markdown 파일 확인 중입니다.



완료했습니다. `repository/report` 폴더에 5개의 markdown 리포트 파일을 생성했습니다.

생성된 파일:
- `Attention Is All You Need-1706.03762v7.md`
- `Efficient Estimation of Word Representations in-1301.3781v3.md`
- `Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks-2005.11401v4.md`
- `Training language models to follow instructions-2203.02155v1.md`
- `Universal Language Model Fine-tuning for Text Classification-1801.06146v5.md`

각 markdown 파일에는:
- 제목
- PDF 파일명
- Abstract
- 전체 추출 텍스트

가 포함되어 있습니다.

제목 추출이 정확하지 않을 수 있습니다. 필요하면 제목 추출 로직을 개선하겠습니다.


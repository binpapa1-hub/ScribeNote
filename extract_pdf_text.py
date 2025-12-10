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


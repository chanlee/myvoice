#!/usr/bin/env python3
"""
텍스트 파일을 읽어서 gTTS를 이용해 MP3 음성 파일을 생성하는 프로그램

사용법:
    python text_to_speech.py input.txt output.mp3 --lang ko
    python text_to_speech.py input.txt output.mp3 --lang en --slow
"""

import argparse
import os
import sys
from gtts import gTTS
from pathlib import Path


def validate_input_file(filepath):
    """입력 파일이 존재하고 읽을 수 있는지 확인"""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"입력 파일을 찾을 수 없습니다: {filepath}")
    
    if not os.path.isfile(filepath):
        raise ValueError(f"입력 경로가 파일이 아닙니다: {filepath}")
    
    if not os.access(filepath, os.R_OK):
        raise PermissionError(f"파일을 읽을 권한이 없습니다: {filepath}")


def read_text_file(filepath, encoding='utf-8'):
    """텍스트 파일을 읽어서 내용을 반환"""
    try:
        with open(filepath, 'r', encoding=encoding) as file:
            content = file.read().strip()
            
        if not content:
            raise ValueError("텍스트 파일이 비어있습니다.")
            
        return content
    
    except UnicodeDecodeError:
        # UTF-8로 읽기 실패 시 다른 인코딩으로 시도
        print("UTF-8 인코딩 실패. CP949 인코딩으로 재시도합니다...")
        try:
            with open(filepath, 'r', encoding='cp949') as file:
                content = file.read().strip()
            return content
        except UnicodeDecodeError:
            raise ValueError("지원되는 인코딩(UTF-8, CP949)으로 파일을 읽을 수 없습니다.")


def create_output_directory(output_path):
    """출력 파일의 디렉터리가 없으면 생성"""
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        print(f"출력 디렉터리를 생성했습니다: {output_dir}")


def text_to_speech(text, output_path, language='ko', slow=False):
    """텍스트를 음성으로 변환하여 MP3 파일로 저장"""
    try:
        print(f"음성 변환을 시작합니다...")
        print(f"- 언어: {language}")
        print(f"- 속도: {'느림' if slow else '보통'}")
        print(f"- 텍스트 길이: {len(text)}자")
        
        # gTTS 객체 생성
        tts = gTTS(text=text, lang=language, slow=slow)
        
        # 출력 디렉터리 생성
        create_output_directory(output_path)
        
        # MP3 파일로 저장
        tts.save(output_path)
        
        print(f"✅ 음성 파일이 성공적으로 생성되었습니다: {output_path}")
        
        # 파일 크기 정보 출력
        file_size = os.path.getsize(output_path)
        print(f"파일 크기: {file_size:,} bytes ({file_size/1024:.1f} KB)")
        
    except Exception as e:
        raise RuntimeError(f"음성 변환 중 오류가 발생했습니다: {str(e)}")


def main():
    """메인 함수"""
    parser = argparse.ArgumentParser(
        description='텍스트 파일을 읽어서 gTTS를 이용해 MP3 음성 파일을 생성합니다.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
사용 예시:
  %(prog)s sample.txt output.mp3
  %(prog)s sample.txt output.mp3 --lang en
  %(prog)s sample.txt output.mp3 --lang ko --slow
  %(prog)s sample.txt voices/korean_voice.mp3 --lang ko

지원 언어 코드:
  ko: 한국어    en: 영어      ja: 일본어    zh: 중국어
  es: 스페인어  fr: 프랑스어  de: 독일어    it: 이탈리아어
        """
    )
    
    # 위치 인수
    parser.add_argument('input_file', 
                       help='읽을 텍스트 파일 경로')
    parser.add_argument('output_file', 
                       help='생성할 MP3 파일 경로')
    
    # 선택적 인수
    parser.add_argument('--lang', '-l', 
                       default='ko',
                       help='음성 언어 코드 (기본값: ko)')
    parser.add_argument('--slow', '-s', 
                       action='store_true',
                       help='느린 속도로 음성 생성')
    parser.add_argument('--encoding', '-e',
                       default='utf-8',
                       help='입력 파일의 문자 인코딩 (기본값: utf-8)')
    
    args = parser.parse_args()
    
    try:
        # 입력 파일 검증
        print(f"📖 입력 파일을 확인합니다: {args.input_file}")
        validate_input_file(args.input_file)
        
        # 텍스트 파일 읽기
        print("📄 텍스트 파일을 읽고 있습니다...")
        text_content = read_text_file(args.input_file, args.encoding)
        
        # 출력 파일 확장자 확인
        if not args.output_file.lower().endswith('.mp3'):
            print("⚠️  출력 파일 확장자를 .mp3로 변경하는 것을 권장합니다.")
        
        # 텍스트를 음성으로 변환
        text_to_speech(
            text=text_content,
            output_path=args.output_file,
            language=args.lang,
            slow=args.slow
        )
        
        print("🎉 프로그램이 성공적으로 완료되었습니다!")
        
    except KeyboardInterrupt:
        print("\n❌ 사용자에 의해 프로그램이 중단되었습니다.")
        sys.exit(1)
        
    except Exception as e:
        print(f"❌ 오류: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
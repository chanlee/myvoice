#!/bin/bash
# 텍스트 음성 변환 프로그램 설치 스크립트
# Text-to-Speech Program Installation Script

echo "🎵 텍스트 음성 변환 프로그램 설치를 시작합니다..."

# Python 버전 확인
echo "📋 Python 버전을 확인합니다..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Python 3가 설치되지 않았습니다. Python 3.8 이상을 설치해주세요."
    exit 1
fi

# 가상환경 생성
if [ ! -d ".venv" ]; then
    echo "🔧 Python 가상환경을 생성합니다..."
    python3 -m venv .venv
    
    if [ $? -ne 0 ]; then
        echo "❌ 가상환경 생성에 실패했습니다."
        exit 1
    fi
    
    echo "✅ 가상환경이 생성되었습니다."
else
    echo "📂 기존 가상환경을 사용합니다."
fi

# 가상환경 활성화
echo "🔄 가상환경을 활성화합니다..."
source .venv/bin/activate

if [ $? -ne 0 ]; then
    echo "❌ 가상환경 활성화에 실패했습니다."
    exit 1
fi

# pip 업그레이드
echo "⬆️  pip을 최신 버전으로 업그레이드합니다..."
pip install --upgrade pip

# 의존성 패키지 설치
echo "📦 필요한 패키지들을 설치합니다..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    echo "✅ requirements.txt로부터 패키지 설치 완료"
elif [ -f "requirements-simple.txt" ]; then
    pip install -r requirements-simple.txt
    echo "✅ requirements-simple.txt로부터 패키지 설치 완료"
else
    echo "⚠️  requirements 파일이 없습니다. gTTS를 직접 설치합니다..."
    pip install gTTS
fi

# 설치 확인
echo "🔍 설치된 패키지를 확인합니다..."
pip list | grep -i gtts

if [ $? -eq 0 ]; then
    echo "🎉 설치가 성공적으로 완료되었습니다!"
    echo ""
    echo "사용법:"
    echo "  python text_to_speech.py input.txt output.mp3"
    echo "  python text_to_speech.py --help  # 도움말 보기"
    echo ""
    echo "가상환경을 활성화하려면:"
    echo "  source .venv/bin/activate"
else
    echo "❌ gTTS 설치 확인에 실패했습니다."
    exit 1
fi
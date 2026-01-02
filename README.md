# notebooklm-to-youtube

NotebookLM에서 생성한 리소스(이미지/오디오/요약)를 받아 유튜브용 MP4와 게시글을 빠르게 만드는 도구 모음입니다. 1단계는 인포그래피 PNG와 M4A 정리, 프롬프트 기록, 로고 합성을 자동화하고, 2단계에서 MP4를 생성합니다. 향후 웹 서비스화도 고려합니다.

## 폴더 구조
- `common/`: 로고(`logo.png`), 게시글 템플릿(`template.md`)
- `posts/YYYYMMDD/notebook-lm-src/`: NotebookLM 원본 입력(예: `notebook-lm-info.md`, `*.m4a`, 원본 이미지)
- `posts/YYYYMMDD/youtube-target/`: 결과물(`infographic.png`, `audio.m4a`, `video.mp4`, `youtube-post.md`)
- `scripts/`: 변환 스크립트

## 빠른 시작
```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

### 1) 인포그래피에 로고 합성
```bash
python scripts/overlay_logo.py \
  --base posts/20260102/notebook-lm-src/unnamed.png \
  --logo common/logo.png \
  --out posts/20260102/youtube-target/infographic.png
```

### 2) 오디오 정리
```bash
cp posts/20260102/notebook-lm-src/*.m4a posts/20260102/youtube-target/audio.m4a
```

### 3) MP4 생성 (이미지 해상도 유지, 오디오 길이 맞춤)
```bash
python scripts/render_mp4.py \
  --image posts/20260102/youtube-target/infographic.png \
  --audio posts/20260102/youtube-target/audio.m4a \
  --out posts/20260102/youtube-target/video.mp4
```

## 게시글 작성
- 게시글 템플릿: `common/template.md`
- 결과물 예시: `posts/20260102/youtube-target/youtube-post.md`

## 참고
- `imageio-ffmpeg`는 최초 실행 시 FFmpeg 바이너리를 다운로드합니다.
- 라이선스는 오픈소스 공개 전 `LICENSE` 파일로 확정해주세요.
- 대용량 산출물(`*.m4a`, `*.mp4`)은 Git에 포함하지 않습니다.

# 오늘의 재활 운동

재활 운동을 혼자 하기 어려운 시니어를 위한 웹앱입니다. 큰 버튼 하나로 운동을 시작하면 움직이는 그림과 음성이 횟수를 세어 주고, 아플 때 안전 안내, 칭찬 도장판, "하기 싫어요" 설명, 의자 일어나기 기록, 치료사 설정을 제공합니다.

TEAM 01 제주 우롱차 프로젝트. 모든 사용자·연락처·건강 데이터는 **가상 데이터**입니다.

## 폴더 구조

| 경로 | 내용 |
|---|---|
| `app/template.html` | 웹앱 원본 (HTML·CSS·JavaScript 한 파일) |
| `app/build.py` | `data/`의 CSV를 웹앱 안에 넣어 `app/index.html`을 만드는 스크립트 |
| `app/index.html` | 완성된 웹앱 (브라우저로 바로 열 수 있음) |
| `data/*.csv` | 가상 데이터 7개 표 |
| `data/make_data.py` | 가상 데이터를 다시 만드는 스크립트 |
| `supabase/migrations/` | Supabase 표, 보안 규칙(RLS), 권한 |
| `supabase/seed.sql` | 가상 데이터를 Supabase에 넣는 SQL |

## 웹앱 다시 만들기

```bash
python3 data/make_data.py data      # (선택) 가상 데이터 다시 만들기
python3 app/build.py data           # app/index.html 생성
```

## 데이터 저장 방식

- Claude 아티팩트 안에서는 claude.ai의 **Supabase 커넥터**(`execute_sql`)로 데이터베이스에 저장합니다. 그래서 웹앱 코드에 API 키나 비밀번호가 들어 있지 않습니다.
- 커넥터를 쓸 수 없으면 브라우저(localStorage)에만 저장합니다.
- `app/template.html`의 `PROJ` 값은 Supabase 프로젝트 주소의 식별자(공개 정보)이며 비밀 키가 아닙니다. 다른 프로젝트를 쓰려면 이 값을 바꾸세요.

## Supabase 처음 설정 (새 프로젝트)

1. Supabase SQL Editor에서 `supabase/migrations/` 파일을 번호 순서대로 실행
2. `supabase/seed.sql` 실행 (가상 데이터)
3. 보안: 로그인하지 않은 사용자(anon)는 모든 표 접근 불가, 로그인한 사용자는 자기 환자(`owner_id`) 기록만 접근 가능

## 주의

- 비밀 키(service_role 키, DB 비밀번호 등)는 절대 이 저장소에 올리지 마세요. `.env` 파일은 `.gitignore`로 제외됩니다.
- 실제 환자 정보는 넣지 마세요. 건강정보는 민감정보라 동의와 별도 보호가 필요합니다.

FROM python:3.11-slim

# 컨테이너 안에서 작업할 디렉토리
WORKDIR /app

# 의존성(패키지 목록) 복사
COPY requirements.txt /app/

# 패키지 설치
RUN pip install --no-cache-dir -r requirements.txt

# 프로젝트 전체 복사
COPY . /app/

# Django가 사용할 포트
EXPOSE 8000

# Django 서버 실행
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN python -m pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# default: run the test-suite
CMD ["pytest", "-q"]

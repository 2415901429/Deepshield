FROM python:3.13-slim
WORKDIR /app
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY model.py .
RUN python -c "import model"
COPY . .
ENV OLLAMA_URL=http://host.docker.internal:11434
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
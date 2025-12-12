# -------------------------
# 1️⃣ Use official Python base
# -------------------------
FROM python:3.11-slim

# -------------------------
# 2️⃣ Set working directory
# -------------------------
WORKDIR /app

# -------------------------
# 3️⃣ Set environment variables
# -------------------------
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8501

# -------------------------
# 4️⃣ Install system dependencies
# -------------------------
RUN apt-get update && apt-get install -y \
    gcc \
    curl \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# -------------------------
# 5️⃣ Copy dependency file
# -------------------------
COPY requirements.txt .

# -------------------------
# 6️⃣ Install dependencies
# -------------------------
RUN pip install --no-cache-dir -r requirements.txt

# -------------------------
# 7️⃣ Copy app source code
# -------------------------
COPY . .

# -------------------------
# 8️⃣ Create non-root user
# -------------------------
RUN useradd -m streamlituser
USER streamlituser

# -------------------------
# 9️⃣ Expose Streamlit port
# -------------------------
EXPOSE 8501

# -------------------------
# 🔟 Health check
# -------------------------
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

# -------------------------
# 1️⃣1️⃣ Start Streamlit app
# -------------------------
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]

FROM paddlepaddle/paddle:3.2.2

WORKDIR /app

# Install only what's needed
RUN pip install "paddleocr[all]" fastapi uvicorn

# COPY ./src .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

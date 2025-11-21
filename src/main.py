from fastapi import FastAPI
from paddleocr import PPStructureV3

app = FastAPI()

pipeline = PPStructureV3(
    use_doc_orientation_classify=False,
    use_doc_unwarping=False
)

@app.get("/")
def root():
    return {"message": "PaddleOCR API"}

@app.post("/parse")
def parse_document(file_path: str):
    """
    Parse document from file path or URL
    PaddleOCR automatically handles:
    - Local images (jpg, png, etc.)
    - PDF files  
    - URLs
    - Files in /paddle directory (mounted from host)
    """
    try:
        output = pipeline.predict(input=file_path)
        results = []     

        # Visualize the results and save the JSON results
        for res in output:
            res.print()

        return ""
        
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

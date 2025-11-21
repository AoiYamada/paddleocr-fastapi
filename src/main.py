import json
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from paddleocr import PaddleOCR

app = FastAPI()

ocr = PaddleOCR(
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False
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
        output = ocr.predict(input=file_path)
        results = []     

        # Visualize the results and save the JSON results
        for res in output:
            results.append(res._to_json())

        return JSONResponse(content=jsonable_encoder(results))
        
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

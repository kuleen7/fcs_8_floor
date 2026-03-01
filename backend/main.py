from fastapi import FastAPI

app = FastAPI()

@app.get("/api/health")
def health():
	return{"status":"healthy","https":True}

@app.get("/api/")
def root():
	return{"message":"secure job platform skeleton running"}


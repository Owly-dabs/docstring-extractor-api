from fastapi import FastAPI
import uvicorn

from logic import extract_docstrings

app = FastAPI()

@app.get("/")
async def health_check():
    return {"status": "ok"}

@app.get("/extract/{repo_owner}/{repo_name}")
async def extract(repo_owner: str, repo_name: str):
    repo_url = f"https://github.com/{repo_owner}/{repo_name}.git"
    docstrings = extract_docstrings(repo_url)

    if docstrings is None:
        return {"status": "extraction failed", "repo_url": repo_url}

    return {"status": "extraction completed", "repo_url": repo_url, "docstrings": docstrings}

if __name__ == "__main__":
    uvicorn.run(app, port=8080, host="0.0.0.0")
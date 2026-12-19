from fastapi import FastAPI, Depends

app = FastAPI()

def get_college_details():
    return {
        "college": "Manit Bhopal",
        "branch": "CSE"
    }

@app.get("/college")
def college_info(details = Depends(get_college_details)):
    return details
from fastapi import FastAPI,HTTPException

app=FastAPI(
   title='Mini API danh sách khóa học với FastAPI' ,
   description='du an quan ly api'
)

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    }
]

@app.get('/health')
def get_greet():
    return {
  "message": "API is running"
}

@app.get('/courses')
def get_course():
    return courses

@app.get('/courses/{course_id}')
def get_couse_id(course_id : int):
    if course_id<0:
        raise HTTPException(
            status_code=400,
            detail='course_id k duoc nho hon 0'
        )
     
    for i in courses:
        if course_id ==i['id']:
            return {
                'message':'da tim thay khoa hoc',
                'data':i
            }
    
    raise HTTPException(
        status_code=404,
        detail='loi k tim thay khoa hoc'
    )
    
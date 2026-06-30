from fastapi import FastAPI

app=FastAPI()

database=[
    {
  "id": 1,
  "title": "FastAPI Basic",
  "author": "Nguyen Van A",
  "category": "web",
  "year": 2023,
  "is_available": True
},
{
  "id": 2,
  "title": "FastAPI Medium",
  "author": "Nguyen Van B",
  "category": "learning",
  "year": 2025,
  "is_available": True
},
{
  "id": 3,
  "title": "FastAPI Hard",
  "author": "Nguyen Van C",
  "category": "network",
  "year": 2029,
  "is_available": False
},
{
  "id": 4,
  "title": "FastAPI Hard",
  "author": "Nguyen Van D",
  "category": "network",
  "year": 2028,
  "is_available": False
}
]

@app.get('/books/statistics')
def get_statistic_books():
    cnt_available=0
    cnt_borrow=0
    for i in database:
        if i['is_available'] is True: 
            cnt_available+=1
        else:
            cnt_borrow+=1
    return {
        'total_books': len(database),
        'available_books': cnt_available,
        'borrowed_books': cnt_borrow
    }


@app.get('/books/categories')
def get_categories_books():
    lst=[]
    for i in database:
        if i['category'] not in lst:
            lst.append(i['category'])
    return {
        'category':lst
    }

@app.get('/books/latest')
def get_max_books():
    max=0
    for i in database:
        if i['year']>max:
            max=i['year']
            a=i
    return {
        'message':'cuon sach co nam lon nhat',
        'data':a
    }


@app.get('/books/sort')
def sort_database():
    database.sort(key=lambda book: book['year'])
    database[::-1]
    return database

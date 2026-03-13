from flask import Flask, jsonify
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, student, course, student_course

app = Flask(__name__)

Database_url = "postgresql://postgresql:xxxx@xxxx/xxx"
engine = create_engine(Database_url)

Session = sessionmaker(bind=engine)
session = Session()

@app.route('/student-courses')
def student_courses():
    
    results = session.query(student.name, course.course_name)\
    .join(student_course, student.id == student_course.student_id)\
    .join(course, course.id == student_course.course_id)\
    .all()
    
    data = []
    for name, course_name in results:
        data.append({
            'student_name': name,
            'course_name': course_name
        })
    return jsonify(data)

if __name__ == '__main__':
    app.run(port=2003, debug=True)
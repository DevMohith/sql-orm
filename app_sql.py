from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

# connecting sql
conn = psycopg2.connect(
    host="xxx.xxx.xxx.xxx",
    database="xxx",
    user="postgres",
    password="xxxxx",
    port=5432
)

@app.route('/student-course')
def student_course():
    
    cursor = conn.cursor()
    
    query = """
    SELECT s.name, c.course_name
    FROM students s
    JOIN student_course sc
    ON s.id = sc.student_id
    JOIN courses c
    ON c.id = sc.course_id
    """
    
    cursor.execute(query)
    results = cursor.fetchall()
    
    data = []
    
    for row in results:
        data.append({
            'student_name': row[0],
            'course_name': row[1]
        })
        
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
    


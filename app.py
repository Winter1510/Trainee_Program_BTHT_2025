from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/process-students', methods=['POST'])
def process_students():
    try:
        data = request.get_json()
        if not data or 'students' not in data:
            return jsonify({"status": "error", "message": "Dữ liệu không hợp lệ."}), 400
        
        student_list = data['students']
        total = len(student_list)
        seen_ids = set()
        duplicates = []
        unique_map = {}

        for s in student_list:
            if s['student_id'] in seen_ids:
                duplicates.append(s)
            else:
                seen_ids.add(s['student_id'])
                unique_map[s['student_id']] = s

        eligible = [s for s in unique_map.values() if s['age'] < 23]

        return jsonify({
            "status": "success",
            "message": "Danh sách đã được xử lý thành công.",
            "total_students": total,
            "duplicate_students": duplicates,
            "students_eligible_for_free_ticket": eligible
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
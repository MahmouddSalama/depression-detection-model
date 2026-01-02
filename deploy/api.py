from flask import Flask, request, jsonify
import load_model

app = Flask(__name__)

@app.route('/')
def home():
	return "Hello world"

@app.route('/uploader', methods = ['GET', 'POST'])
def upload_file():
    
    if request.method == 'POST':
        f = request.files['file']
        f.save('deploy\images\\'+f.filename)
        print('images\\'+f.filename)
        results = load_model.pip_line('deploy\images\\'+f.filename) 
        if(results==1):
            suggestions=[]
            suggestions.append('you must visit the doctor')
            suggestions += load_model.get_random_suggestions(results)
        else:
            suggestions = load_model.get_random_suggestions(results)
        
        return jsonify(
            {
                'obj':load_model.d[results],
                'suggestions':suggestions,
            }
            )

if __name__ == "__main__":
    app.run(debug=True, port=5000, host='0.0.0.0')
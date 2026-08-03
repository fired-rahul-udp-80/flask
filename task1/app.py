from flask import Flask , render_template, request

app = Flask(__name__)

@app.route('/' , methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        # Process the form data here
        print(email, password)
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


if __name__ == "__main__":
    app.run(debug=True)


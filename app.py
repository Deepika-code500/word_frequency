from flask import Flask, render_template, request

# Create the Flask app
app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    word_count = {}
    total_words = 0
    most_common = ''
    labels = []
    counts = []

    if request.method == 'POST':
        text = request.form['text']
        words = text.split()
        total_words = len(words)

        for word in words:
            word = word.lower().strip('.,!?()[]{}"')
            if word in word_count:
                word_count[word] += 1
            else:
                word_count[word] = 1

        if word_count:
            most_common = max(word_count, key=word_count.get)
            labels = list(word_count.keys())
            counts = list(word_count.values())

    return render_template('index.html',
                           word_count=word_count,
                           total_words=total_words,
                           most_common=most_common,
                           labels=labels,
                           counts=counts)



if __name__ == '__main__':
    app.run(debug=True)

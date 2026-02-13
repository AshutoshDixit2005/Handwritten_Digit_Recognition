from flask import Flask, render_template, request, jsonify
import numpy as np
import base64
from PIL import Image
import io
from tensorflow.keras.models import load_model

app = Flask(__name__)

model = load_model("digit_model.h5")

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json['image']
    encoded = data.split(",")[1]
    image_bytes = base64.b64decode(encoded)

    img = Image.open(io.BytesIO(image_bytes)).convert("L")
    img = img.resize((28, 28))
    img = np.array(img)
    img = img / 255.0
    img = img.reshape(1, 28, 28, 1)

    prediction = np.argmax(model.predict(img))

    return jsonify({"prediction": int(prediction)})

if __name__ == "__main__":
    app.run(debug=True)

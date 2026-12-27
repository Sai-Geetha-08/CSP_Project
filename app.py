from flask import Flask, render_template, request
import sqlite3
from sentence_transformers import SentenceTransformer, util
import json

app = Flask(__name__)

print("Loading neural model...")

model = SentenceTransformer('all-MiniLM-L6-v2')

print("Neural model loaded successfully.")


def load_plants():

    conn = sqlite3.connect('plants.db')

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            plant_name,
            scientific_name,
            uses,
            forms,
            side_effects,
            cautions,
            telugu_info,
            hindi_info
        FROM medicinal_plants
    """)

    plants = cursor.fetchall()

    conn.close()

    return plants


plants = load_plants()

print("Creating plant embeddings...")

plant_texts = []

for plant in plants:

    plant_name = plant[1]
    uses = plant[3]

    text = f"{plant_name}. {uses}"

    plant_texts.append(text)


plant_embeddings = model.encode(
    plant_texts,
    convert_to_tensor=True
)

print("Plant embeddings created successfully.")


@app.route('/')
def home():

    return render_template('form.html')


@app.route('/recommend', methods=['POST'])
def recommend():

    health_problem = request.form.get(
        'health_problem',
        ''
    ).strip()

    symptoms = request.form.get(
        'symptoms',
        ''
    ).strip()

    age = request.form.get(
        'age',
        ''
    ).strip()

    gender = request.form.get(
        'gender',
        ''
    ).strip()

    pregnancy = request.form.get(
        'pregnancy',
        ''
    ).strip()

    feeding = request.form.get(
        'feeding',
        ''
    ).strip()

    user_input = f"{health_problem}. {symptoms}".strip()


    if not user_input or user_input == '.':

        return render_template(
            'result.html',
            recommendations=[],
            health_problem=health_problem,
            symptoms=symptoms,
            age=age,
            gender=gender,
            pregnancy=pregnancy,
            feeding=feeding
        )


    user_embedding = model.encode(
        user_input,
        convert_to_tensor=True
    )


    similarities = util.cos_sim(
        user_embedding,
        plant_embeddings
    )[0]


    recommendations = []

    threshold = 0.25


    for index, similarity in enumerate(similarities):

        similarity_value = similarity.item()

        if similarity_value < threshold:
            continue


        plant = plants[index]


        percentage = round(
            max(
                0,
                min(similarity_value * 100, 100)
            )
        )


        if similarity_value >= 0.60:

            match_level = "High"

        elif similarity_value >= 0.40:

            match_level = "Medium"

        else:

            match_level = "Low"


        recommendations.append({

            'plant': plant,

            'similarity': similarity_value,

            'percentage': percentage,

            'match_level': match_level

        })


    recommendations.sort(
        key=lambda x: x['similarity'],
        reverse=True
    )


    recommendations = recommendations[:5]


    return render_template(

        'result.html',

        recommendations=recommendations,

        health_problem=health_problem,

        symptoms=symptoms,

        age=age,

        gender=gender,

        pregnancy=pregnancy,

        feeding=feeding

    )


if __name__ == '__main__':

    app.run(
        debug=True,
        port=8000
    )
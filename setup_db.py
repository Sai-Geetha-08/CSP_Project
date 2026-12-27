
import sqlite3

conn = sqlite3.connect('plants.db')
cursor = conn.cursor()

# Create the medicinal_plants table
cursor.execute('''
CREATE TABLE IF NOT EXISTS medicinal_plants (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    plant_name TEXT NOT NULL,
    scientific_name TEXT,
    uses TEXT,
    forms TEXT,
    side_effects TEXT,
    cautions TEXT
)
''')

# Remove old records so that running this file
# does not create duplicate plants
cursor.execute('DELETE FROM medicinal_plants')

# ---------------------------------------------------------
# 12 Medicinal Plants
# ---------------------------------------------------------

plants = [

    (
        'Tulsi',
        'Ocimum tenuiflorum',
        'cold, cough, sore throat, mild congestion, respiratory discomfort',
        'tea, fresh leaves',
        'May cause stomach discomfort or irritation in some people',
        'Use cautiously if allergic or if symptoms are severe; not a substitute for medical treatment'
    ),

    (
        'Ginger',
        'Zingiber officinale',
        'nausea, digestion, indigestion, bloating, cold, cough, sore throat, mild stomach discomfort',
        'tea, fresh ginger, food',
        'May cause abdominal discomfort, heartburn, diarrhea, or mouth and throat irritation',
        'People taking medicines should check with a healthcare professional before using concentrated preparations'
    ),

    (
        'Turmeric',
        'Curcuma longa',
        'digestion, indigestion, minor skin irritation, inflammation, mild joint discomfort',
        'food, powder, tea, topical preparations',
        'May cause nausea, stomach upset, acid reflux, diarrhea, or constipation',
        'Avoid high-dose supplements without professional advice; concentrated products may have safety concerns'
    ),

    (
        'Peppermint',
        'Mentha × piperita',
        'digestion, indigestion, nausea, bloating, mild stomach discomfort',
        'tea, leaves, commonly used peppermint preparations',
        'May cause heartburn, nausea, abdominal pain, or dry mouth',
        'People with acid reflux may experience worsening symptoms; avoid inappropriate use of concentrated oil'
    ),

    (
        'Aloe Vera',
        'Aloe barbadensis',
        'skin irritation, dry skin, minor skin discomfort, minor burns',
        'topical gel',
        'Topical use may occasionally cause burning, itching, rash, or skin irritation',
        'Use topical gel only as directed; oral aloe products have different safety concerns and should not be assumed safe'
    ),

    (
        'Chamomile',
        'Matricaria chamomilla',
        'stress, relaxation, mild digestive discomfort, mild anxiety, sleep difficulty',
        'tea, dried flowers, oral preparations',
        'May cause nausea, dizziness, or allergic reactions',
        'People allergic to ragweed, chrysanthemums, marigolds, or daisies may be more likely to react'
    ),

    (
        'Fenugreek',
        'Trigonella foenum-graecum',
        'digestion, mild digestive discomfort, bloating, menstrual discomfort,Hair loss, lactation support',
        'seeds, tea, food',
        'May cause diarrhea, nausea, gas, stomach discomfort, or allergic reactions',
        'Avoid medicinal amounts during pregnancy; people taking medicines should check for possible interactions'
    ),

    (
        'Cinnamon',
        'Cinnamomum verum',
        'digestion, mild stomach discomfort, bloating, common cold discomfort',
        'tea, food, powder',
        'Large amounts or prolonged use may cause stomach problems or allergic reactions',
        'Avoid excessive amounts; some cinnamon products contain coumarin, which may be a concern with prolonged use'
    ),

    (
        'Eucalyptus',
        'Eucalyptus globulus',
        'cough, nasal congestion, respiratory discomfort, cold-related congestion',
        'steam, diluted preparations',
        'Concentrated eucalyptus products may cause irritation or other harmful effects if misused',
        'Do not ingest eucalyptus oil; use preparations according to their directions and keep concentrated products away from children'
    ),

    (
        'Neem',
        'Azadirachta indica',
        'minor skin irritation, skin discomfort, oily skin, minor skin problems',
        'topical preparations, leaves',
        'May cause skin irritation or allergic reactions in sensitive people',
        'Avoid using concentrated preparations without appropriate guidance; do not assume topical products are safe to ingest'
    ),

    (
        'Licorice',
        'Glycyrrhiza glabra',
        'sore throat, cough, digestive discomfort, mild stomach irritation',
        'tea, dried root, food preparations',
        'Large or prolonged amounts may cause high blood pressure, low potassium, or abnormal heart rhythm',
        'People with high blood pressure, heart or kidney conditions should avoid medicinal amounts unless advised by a healthcare professional'
    ),

    (
        'Lemongrass',
        'Cymbopogon citratus',
        'digestion, mild stomach discomfort, bloating, relaxation, stress',
        'tea, food, leaves',
        'May cause stomach discomfort or irritation in some people',
        'Use moderate food or tea amounts; avoid assuming concentrated preparations are equivalent to normal food use'
    )
]

# Insert all plants
cursor.executemany('''
INSERT INTO medicinal_plants
(plant_name, scientific_name, uses, forms, side_effects, cautions)
VALUES (?, ?, ?, ?, ?, ?)
''', plants)

conn.commit()
conn.close()

print("Database setup completed successfully!")
print(f"{len(plants)} medicinal plants added to the database.")

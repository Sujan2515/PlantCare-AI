"""
PlantCare AI - Disease Information Database

Supported plants:
- Bell Pepper
- Potato
- Tomato

Total supported classes: 15

This information provides general plant-care guidance
and is not a substitute for expert diagnosis.
"""


DISEASE_INFO = {

    # ======================================================
    # 1. PEPPER - BACTERIAL SPOT
    # ======================================================

    "Pepper__bell___Bacterial_spot": {

        "name": "Bell Pepper Bacterial Spot",

        "plant": "Bell Pepper",

        "description": (
            "Bacterial spot is a plant disease that "
            "can affect pepper leaves, stems and fruits. "
            "It is commonly associated with warm and "
            "humid conditions and may reduce plant "
            "health and productivity."
        ),

        "symptoms": [

            "Small dark spots on leaves.",

            "Brown lesions that may have yellow margins.",

            "Yellowing of affected leaves.",

            "Severe infection may cause leaf drop."

        ],

        "actions": [

            "Inspect nearby leaves for similar symptoms.",

            "Remove severely affected leaves when appropriate.",

            "Avoid handling plants while the foliage is wet.",

            "Consult a local agricultural expert for suitable "
            "treatment options."

        ],

        "prevention": [

            "Use healthy seedlings and disease-free seeds.",

            "Avoid overhead watering where possible.",

            "Maintain adequate spacing between plants.",

            "Clean gardening tools regularly."

        ]

    },


    # ======================================================
    # 2. PEPPER - HEALTHY
    # ======================================================

    "Pepper__bell___healthy": {

        "name": "Healthy Bell Pepper Leaf",

        "plant": "Bell Pepper",

        "description": (
            "The uploaded leaf resembles a healthy "
            "bell pepper leaf within the model's "
            "supported classification categories."
        ),

        "symptoms": [

            "Generally uniform green leaf color.",

            "No obvious disease lesions.",

            "No significant abnormal discoloration.",

            "Normal leaf appearance and structure."

        ],

        "actions": [

            "Continue routine plant care.",

            "Monitor leaves regularly for changes.",

            "Provide adequate water and nutrients.",

            "Inspect the underside of leaves periodically."

        ],

        "prevention": [

            "Maintain good plant hygiene.",

            "Provide suitable sunlight and ventilation.",

            "Avoid excessive watering.",

            "Inspect new plants before placing them "
            "near existing crops."

        ]

    },


    # ======================================================
    # 3. POTATO - EARLY BLIGHT
    # ======================================================

    "Potato___Early_blight": {

        "name": "Potato Early Blight",

        "plant": "Potato",

        "description": (
            "Early blight is commonly associated with "
            "Alternaria fungi. It can affect potato "
            "foliage and reduce the plant's ability "
            "to produce energy through photosynthesis."
        ),

        "symptoms": [

            "Dark brown spots on leaves.",

            "Concentric rings forming a target-like pattern.",

            "Yellowing around lesions.",

            "Older leaves are often affected first."

        ],

        "actions": [

            "Inspect other leaves for similar lesions.",

            "Remove heavily affected foliage when appropriate.",

            "Reduce unnecessary leaf wetness.",

            "Seek local expert guidance if symptoms "
            "continue spreading."

        ],

        "prevention": [

            "Rotate crops between growing seasons.",

            "Maintain balanced plant nutrition.",

            "Remove infected crop debris.",

            "Provide sufficient spacing and airflow."

        ]

    },


    # ======================================================
    # 4. POTATO - LATE BLIGHT
    # ======================================================

    "Potato___Late_blight": {

        "name": "Potato Late Blight",

        "plant": "Potato",

        "description": (
            "Late blight is a potentially serious "
            "potato disease associated with "
            "Phytophthora infestans. It can spread "
            "rapidly under favorable cool and "
            "humid conditions."
        ),

        "symptoms": [

            "Dark brown or black leaf lesions.",

            "Irregular water-soaked patches.",

            "Rapid deterioration of foliage.",

            "Possible pale growth on the underside "
            "of infected leaves in humid conditions."

        ],

        "actions": [

            "Inspect nearby potato and tomato plants.",

            "Limit unnecessary contact with affected plants.",

            "Separate affected plants where practical.",

            "Contact a local agricultural expert promptly "
            "if late blight is suspected."

        ],

        "prevention": [

            "Use healthy seed potatoes.",

            "Monitor plants during cool and wet weather.",

            "Avoid prolonged leaf wetness.",

            "Follow locally recommended disease "
            "management practices."

        ]

    },


    # ======================================================
    # 5. POTATO - HEALTHY
    # ======================================================

    "Potato___healthy": {

        "name": "Healthy Potato Leaf",

        "plant": "Potato",

        "description": (
            "The uploaded image resembles a healthy "
            "potato leaf among the conditions "
            "supported by PlantCare AI."
        ),

        "symptoms": [

            "Normal green coloration.",

            "No obvious dark disease lesions.",

            "Generally intact leaf structure.",

            "No major visible abnormality."

        ],

        "actions": [

            "Continue regular watering and care.",

            "Monitor the plant for new symptoms.",

            "Maintain balanced soil nutrition.",

            "Inspect foliage periodically."

        ],

        "prevention": [

            "Use healthy planting material.",

            "Maintain good garden hygiene.",

            "Avoid excessive moisture on foliage.",

            "Rotate crops where appropriate."

        ]

    },


    # ======================================================
    # 6. TOMATO - BACTERIAL SPOT
    # ======================================================

    "Tomato_Bacterial_spot": {

        "name": "Tomato Bacterial Spot",

        "plant": "Tomato",

        "description": (
            "Bacterial spot is a disease that may "
            "affect tomato leaves, stems and fruits. "
            "It is commonly favored by warm and "
            "wet growing conditions."
        ),

        "symptoms": [

            "Small dark spots on leaves.",

            "Brown or black irregular lesions.",

            "Possible yellowing around affected areas.",

            "Severe infection may cause defoliation."

        ],

        "actions": [

            "Inspect nearby leaves and fruits.",

            "Remove heavily affected leaves when appropriate.",

            "Avoid working with wet foliage.",

            "Consult an agricultural specialist for "
            "appropriate local management."

        ],

        "prevention": [

            "Use healthy seeds and seedlings.",

            "Avoid overhead irrigation where possible.",

            "Maintain adequate plant spacing.",

            "Clean tools before moving between plants."

        ]

    },


    # ======================================================
    # 7. TOMATO - EARLY BLIGHT
    # ======================================================

    "Tomato_Early_blight": {

        "name": "Tomato Early Blight",

        "plant": "Tomato",

        "description": (
            "Early blight is a common tomato disease "
            "associated with Alternaria fungi. "
            "It can affect leaves and stems and may "
            "reduce plant productivity."
        ),

        "symptoms": [

            "Brown spots with concentric rings.",

            "Target-like patterns on older leaves.",

            "Yellowing around affected areas.",

            "Premature drying or dropping of leaves."

        ],

        "actions": [

            "Inspect older and lower leaves carefully.",

            "Remove severely affected leaves when appropriate.",

            "Maintain balanced plant nutrition.",

            "Seek expert advice if the disease progresses."

        ],

        "prevention": [

            "Rotate tomato crops.",

            "Remove infected plant debris.",

            "Avoid unnecessary overhead watering.",

            "Provide adequate airflow around plants."

        ]

    },


    # ======================================================
    # 8. TOMATO - LATE BLIGHT
    # ======================================================

    "Tomato_Late_blight": {

        "name": "Tomato Late Blight",

        "plant": "Tomato",

        "description": (
            "Late blight is a serious tomato disease "
            "associated with Phytophthora infestans. "
            "It can affect leaves, stems and fruits "
            "and may spread rapidly in cool and "
            "humid conditions."
        ),

        "symptoms": [

            "Large irregular brown or dark lesions.",

            "Water-soaked patches on leaves.",

            "Rapid deterioration of foliage.",

            "Possible pale growth beneath leaves "
            "during humid conditions."

        ],

        "actions": [

            "Inspect surrounding tomato and potato plants.",

            "Separate affected plants where practical.",

            "Avoid unnecessary movement through wet foliage.",

            "Seek local agricultural advice promptly "
            "if late blight is suspected."

        ],

        "prevention": [

            "Monitor plants during wet and cool weather.",

            "Use healthy seedlings.",

            "Reduce prolonged leaf wetness.",

            "Follow local disease-management guidance."

        ]

    },


    # ======================================================
    # 9. TOMATO - LEAF MOLD
    # ======================================================

    "Tomato_Leaf_Mold": {

        "name": "Tomato Leaf Mold",

        "plant": "Tomato",

        "description": (
            "Leaf mold is a fungal disease commonly "
            "associated with Passalora fulva. "
            "It is often favored by high humidity "
            "and limited airflow."
        ),

        "symptoms": [

            "Pale green or yellow patches on upper "
            "leaf surfaces.",

            "Olive-green or brown velvety growth "
            "beneath leaves.",

            "Yellowing of affected foliage.",

            "Severe cases may cause leaf drying."

        ],

        "actions": [

            "Inspect the underside of affected leaves.",

            "Improve airflow around plants.",

            "Remove heavily affected foliage when appropriate.",

            "Consult a local expert if symptoms spread."

        ],

        "prevention": [

            "Maintain suitable ventilation.",

            "Avoid excessive humidity around foliage.",

            "Provide adequate spacing.",

            "Keep greenhouse and gardening surfaces clean."

        ]

    },


    # ======================================================
    # 10. TOMATO - SEPTORIA LEAF SPOT
    # ======================================================

    "Tomato_Septoria_leaf_spot": {

        "name": "Tomato Septoria Leaf Spot",

        "plant": "Tomato",

        "description": (
            "Septoria leaf spot is a fungal disease "
            "commonly associated with Septoria "
            "lycopersici. It mainly affects tomato "
            "foliage and may cause extensive leaf loss."
        ),

        "symptoms": [

            "Numerous small circular spots.",

            "Gray or light-colored centers with "
            "darker margins.",

            "Possible tiny dark structures within lesions.",

            "Yellowing and drying of affected leaves."

        ],

        "actions": [

            "Inspect lower leaves for early symptoms.",

            "Remove severely affected foliage when appropriate.",

            "Avoid splashing soil onto leaves.",

            "Seek agricultural guidance if symptoms "
            "continue spreading."

        ],

        "prevention": [

            "Use clean gardening tools.",

            "Avoid overhead irrigation where possible.",

            "Remove infected crop debris.",

            "Rotate crops and maintain adequate spacing."

        ]

    },


    # ======================================================
    # 11. TOMATO - SPIDER MITES
    # ======================================================

    "Tomato_Spider_mites_Two_spotted_spider_mite": {

        "name": "Tomato Two-Spotted Spider Mites",

        "plant": "Tomato",

        "description": (
            "Two-spotted spider mites are small "
            "plant-feeding pests that may damage "
            "tomato foliage. Infestations are often "
            "favored by warm and dry conditions."
        ),

        "symptoms": [

            "Tiny pale or yellow speckles on leaves.",

            "Bronzing or yellowing of foliage.",

            "Fine webbing during heavier infestations.",

            "Leaves may become dry or distorted."

        ],

        "actions": [

            "Inspect the underside of leaves.",

            "Look for tiny moving mites and fine webbing.",

            "Separate heavily affected plants where practical.",

            "Consult a local expert for suitable pest "
            "management options."

        ],

        "prevention": [

            "Inspect plants regularly.",

            "Avoid unnecessary plant stress.",

            "Monitor conditions that favor mite outbreaks.",

            "Check newly introduced plants for pests."

        ]

    },


    # ======================================================
    # 12. TOMATO - TARGET SPOT
    # ======================================================

    "Tomato__Target_Spot": {

        "name": "Tomato Target Spot",

        "plant": "Tomato",

        "description": (
            "Target spot is a tomato disease commonly "
            "associated with Corynespora cassiicola. "
            "It can produce characteristic lesions "
            "on leaves and sometimes other plant parts."
        ),

        "symptoms": [

            "Brown circular or irregular lesions.",

            "Concentric rings resembling a target.",

            "Yellowing around some affected areas.",

            "Severe infection may result in leaf loss."

        ],

        "actions": [

            "Inspect surrounding foliage for similar lesions.",

            "Remove heavily affected leaves when appropriate.",

            "Improve airflow around the plant.",

            "Seek local expert advice if symptoms progress."

        ],

        "prevention": [

            "Maintain adequate plant spacing.",

            "Reduce prolonged foliage wetness.",

            "Remove infected plant debris.",

            "Follow suitable crop rotation practices."

        ]

    },


    # ======================================================
    # 13. TOMATO - YELLOW LEAF CURL VIRUS
    # ======================================================

    "Tomato__Tomato_YellowLeaf__Curl_Virus": {

        "name": "Tomato Yellow Leaf Curl Virus",

        "plant": "Tomato",

        "description": (
            "Tomato yellow leaf curl virus is a viral "
            "disease commonly transmitted by whiteflies. "
            "It may affect plant growth and reduce "
            "fruit production."
        ),

        "symptoms": [

            "Upward curling of leaf edges.",

            "Yellowing of leaf margins.",

            "Reduced leaf size.",

            "Stunted plant growth."

        ],

        "actions": [

            "Inspect plants for whitefly activity.",

            "Separate suspected infected plants "
            "where practical.",

            "Monitor nearby tomato plants.",

            "Seek expert guidance regarding infected "
            "plants and whitefly management."

        ],

        "prevention": [

            "Use healthy seedlings.",

            "Monitor and manage whitefly populations.",

            "Use suitable insect exclusion measures.",

            "Follow locally recommended resistant "
            "varieties and management practices."

        ]

    },


    # ======================================================
    # 14. TOMATO - MOSAIC VIRUS
    # ======================================================

    "Tomato__Tomato_mosaic_virus": {

        "name": "Tomato Mosaic Virus",

        "plant": "Tomato",

        "description": (
            "Tomato mosaic virus is a viral disease "
            "that can cause characteristic mosaic "
            "patterns and distortions in tomato leaves. "
            "It may affect growth and productivity."
        ),

        "symptoms": [

            "Light and dark green mosaic patterns.",

            "Mottled or uneven leaf coloration.",

            "Leaf distortion or curling.",

            "Possible reduced plant growth."

        ],

        "actions": [

            "Inspect surrounding plants for symptoms.",

            "Avoid unnecessary handling of affected plants.",

            "Clean hands and tools after contact.",

            "Consult a local expert regarding suspected "
            "viral infection."

        ],

        "prevention": [

            "Use healthy planting material.",

            "Maintain good hand and tool hygiene.",

            "Avoid introducing infected plant material.",

            "Follow appropriate crop sanitation practices."

        ]

    },


    # ======================================================
    # 15. TOMATO - HEALTHY
    # ======================================================

    "Tomato_healthy": {

        "name": "Healthy Tomato Leaf",

        "plant": "Tomato",

        "description": (
            "The uploaded image resembles a healthy "
            "tomato leaf among the categories "
            "supported by PlantCare AI."
        ),

        "symptoms": [

            "Generally normal green coloration.",

            "No obvious disease-related lesions.",

            "Normal leaf structure.",

            "No major visible discoloration."

        ],

        "actions": [

            "Continue routine plant care.",

            "Monitor leaves for changes.",

            "Provide suitable water and nutrients.",

            "Inspect the plant regularly."

        ],

        "prevention": [

            "Maintain good plant hygiene.",

            "Provide adequate sunlight and airflow.",

            "Avoid excessive watering.",

            "Inspect new seedlings before planting."

        ]

    }

}
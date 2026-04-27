# disease_info.py

disease_info = {
    "Tomato_Healthy": {
        "English": {
            "description": "Leaf is healthy with no signs of infection.",
            "symptoms": "No spots, normal green color.",
            "treatment": "No treatment required.",
            "prevention": "Maintain proper hygiene.",
            "pesticides": [],
            "source": ""
        },
        "Hindi": {
            "description": "पत्ती स्वस्थ है और संक्रमण के कोई संकेत नहीं हैं।",
            "symptoms": "कोई धब्बा नहीं, सामान्य हरा रंग।",
            "treatment": "कोई उपचार आवश्यक नहीं।",
            "prevention": "साफ-सफाई बनाए रखें।",
            "pesticides": [],
            "source": ""
        },
        "Marathi": {
            "description": "पाने निरोगी आहेत, कोणतेही संसर्ग नाही.",
            "symptoms": "कोणतेही डाग नाहीत, सामान्य हिरवा रंग.",
            "treatment": "कोणतीही उपचार आवश्यक नाही.",
            "prevention": "स्वच्छता राखा.",
            "pesticides": [],
            "source": ""
        }
    },

    "Tomato_Early_Blight": {
        "English": {
            "description": "Early blight causes brown concentric spots on older leaves.",
            "symptoms": "Brown spots with concentric rings on older leaves.",
            "treatment": "Use fungicides like Mancozeb or Copper Oxychloride.",
            "prevention": "Rotate crops and remove infected leaves.",
            "pesticides": ["Mancozeb", "Copper Oxychloride"],
            "source": "https://icar.org.in/"
        },
        "Hindi": {
            "description": "प्रारम्भिक ब्लाइट पुराने पत्तों पर भूरे छल्ले बनाता है।",
            "symptoms": "पुराने पत्तों पर भूरे छल्ले।",
            "treatment": "मेंकोजेब या कॉपर ऑक्सीक्लोराइड का उपयोग करें।",
            "prevention": "फसल चक्रीकरण और संक्रमित पत्ते हटाएँ।",
            "pesticides": ["Mancozeb", "Copper Oxychloride"],
            "source": "https://icar.org.in/"
        },
        "Marathi": {
            "description": "प्रारंभीक ब्लाइट जुन्या पानांवर तपकिरी वर्तुळे निर्माण करते.",
            "symptoms": "जुन्या पानांवर तपकिरी वर्तुळे.",
            "treatment": "मॅन्कोझेब किंवा कॉपर ऑक्सीक्लोराइड वापरा.",
            "prevention": "पिकांची फेरफार व संक्रमित पाने काढा.",
            "pesticides": ["Mancozeb", "Copper Oxychloride"],
            "source": "https://icar.org.in/"
        }
    },

    "Tomato_Late_Blight": {
        "English": {
            "description": "Late blight spreads rapidly causing dark lesions and rot.",
            "symptoms": "Dark lesions on leaves and fruits, rapid decay.",
            "treatment": "Apply Metalaxyl, Ridomil Gold or recommended fungicides.",
            "prevention": "Avoid overhead irrigation; remove infected plants.",
            "pesticides": ["Metalaxyl", "Ridomil Gold"],
            "source": "https://icar.org.in/"
        },
        "Hindi": {
            "description": "लेट ब्लाइट तेज़ी से फैलता है और पत्तियों व फलों पर काले धब्बे बनाता है।",
            "symptoms": "पत्तियों और फलों पर गहरे धब्बे।",
            "treatment": "मेटालैक्सिल या रिडोमिल गोल्ड लगाएँ।",
            "prevention": "ऊपर से सिंचाई से बचें और संक्रमित पौधे हटाएँ।",
            "pesticides": ["Metalaxyl", "Ridomil Gold"],
            "source": "https://icar.org.in/"
        },
        "Marathi": {
            "description": "लेट ब्लाइट वेगाने पसरतो आणि पाने व फळांवर गडद डाग निर्माण करतो.",
            "symptoms": "पानांवर व फळांवर गडद डाग.",
            "treatment": "मेटालॅक्सिल किंवा रिडोमिल गोल्ड वापरा.",
            "prevention": "वरून पाणी देणे टाळा व संक्रमित झाडे काढा.",
            "pesticides": ["Metalaxyl", "Ridomil Gold"],
            "source": "https://icar.org.in/"
        }
    },

    "Corn_Healthy": {
        "English": {
            "description": "Leaf is healthy with no signs of disease.",
            "symptoms": "Green and intact leaves.",
            "treatment": "No treatment required.",
            "prevention": "Maintain crop hygiene.",
            "pesticides": [],
            "source": ""
        },
        "Hindi": {
            "description": "मक्का की पत्ती स्वस्थ है।",
            "symptoms": "हरा और पूरा पत्ता।",
            "treatment": "कोई उपचार आवश्यक नहीं।",
            "prevention": "फसल की सफाई बनाए रखें।",
            "pesticides": [],
            "source": ""
        },
        "Marathi": {
            "description": "मका निरोगी आहे.",
            "symptoms": "हिरवे व तंदुरुस्त पान.",
            "treatment": "कोणतेही उपचार आवश्यक नाही.",
            "prevention": "शेती स्वच्छ ठेवा.",
            "pesticides": [],
            "source": ""
        }
    },

    "Corn_Leaf_Spot": {
        "English": {
            "description": "Leaf spot causes small brown or yellow spots on corn leaves.",
            "symptoms": "Small brown or yellow spots on leaves.",
            "treatment": "Use fungicides like Zineb or Mancozeb.",
            "prevention": "Avoid overhead irrigation and ensure spacing.",
            "pesticides": ["Zineb", "Mancozeb"],
            "source": "https://icar.org.in/"
        },
        "Hindi": {
            "description": "लीफ स्पॉट पत्तियों पर छोटे भूरे/पीले धब्बे बनाता है।",
            "symptoms": "छोटे भूरे या पीले धब्बे।",
            "treatment": "जीनेब या मेंकोजेब का उपयोग करें।",
            "prevention": "ऊपरी सिंचाई से बचें।",
            "pesticides": ["Zineb", "Mancozeb"],
            "source": "https://icar.org.in/"
        },
        "Marathi": {
            "description": "लीफ स्पॉट पानावर छोटे तपकिरी डाग करतो.",
            "symptoms": "लहान तपकिरी किंवा पिवळे डाग.",
            "treatment": "झिनेब किंवा मॅन्कोझेब वापरा.",
            "prevention": "वरून पाणी देणे टाळा.",
            "pesticides": ["Zineb", "Mancozeb"],
            "source": "https://icar.org.in/"
        }
    },

    "Rice_Healthy": {
        "English": {
            "description": "Rice leaf is healthy with no disease signs.",
            "symptoms": "Green leaves, no discoloration.",
            "treatment": "No treatment needed.",
            "prevention": "Maintain field hygiene.",
            "pesticides": [],
            "source": ""
        },
        "Hindi": {
            "description": "धान की पत्ती स्वस्थ है।",
            "symptoms": "हरा पत्ता, कोई रंग बदल नहीं।",
            "treatment": "कोई उपचार आवश्यक नहीं।",
            "prevention": "क्षेत्र की सफाई बनाए रखें।",
            "pesticides": [],
            "source": ""
        },
        "Marathi": {
            "description": "तांदळाची पाने निरोगी आहेत.",
            "symptoms": "हिरवाई, रंग बदल नाही.",
            "treatment": "कोणतीही उपचार आवश्यक नाही.",
            "prevention": "शेत स्वच्छ ठेवा.",
            "pesticides": [],
            "source": ""
        }
    },

    "Rice_Brown_Spot": {
        "English": {
            "description": "Brown spot causes brown lesions on rice leaves.",
            "symptoms": "Brown lesions on leaves, reduced growth.",
            "treatment": "Apply Captan or Mancozeb.",
            "prevention": "Use disease-free seeds.",
            "pesticides": ["Captan", "Mancozeb"],
            "source": "https://icar.org.in/"
        },
        "Hindi": {
            "description": "ब्राउन स्पॉट पत्तियों पर भूरे धब्बे बनाता है।",
            "symptoms": "पत्तियों पर भूरे धब्बे, वृद्धि कम।",
            "treatment": "कैप्टन या मेंकोजेब का उपयोग करें।",
            "prevention": "रोगमुक्त बियाणे उपयोग करें।",
            "pesticides": ["Captan", "Mancozeb"],
            "source": "https://icar.org.in/"
        },
        "Marathi": {
            "description": "ब्राउन स्पॉट पानांवर तपकिरी डाग करतो.",
            "symptoms": "पानांवर तपकिरी डाग, वाढ कमी होते.",
            "treatment": "कॅप्टन किंवा मॅन्कोझेब वापरा.",
            "prevention": "रोगमुक्त बियाणे वापरा.",
            "pesticides": ["Captan", "Mancozeb"],
            "source": "https://icar.org.in/"
        }
    },

    "Groundnut_Healthy": {
        "English": {
            "description": "Groundnut leaf is healthy.",
            "symptoms": "Green and intact leaves.",
            "treatment": "No treatment required.",
            "prevention": "Maintain hygiene.",
            "pesticides": [],
            "source": ""
        },
        "Hindi": {
            "description": "मूंगफली का पत्ता स्वस्थ है।",
            "symptoms": "हरा और पूरा पत्ता।",
            "treatment": "कोई उपचार आवश्यक नहीं।",
            "prevention": "सफाई बनाए रखें।",
            "pesticides": [],
            "source": ""
        },
        "Marathi": {
            "description": "शेंगदाण्याची पाने निरोगी आहेत.",
            "symptoms": "हिरवी आणि संपूर्ण पाने.",
            "treatment": "कोणतीही उपचार आवश्यक नाही.",
            "prevention": "स्वच्छता राखा.",
            "pesticides": [],
            "source": ""
        }
    },

    "Groundnut_Rust": {
        "English": {
            "description": "Rust causes orange-brown pustules on leaves.",
            "symptoms": "Orange-brown pustules on leaves.",
            "treatment": "Use Hexaconazole or Mancozeb.",
            "prevention": "Avoid excess irrigation and keep spacing.",
            "pesticides": ["Hexaconazole", "Mancozeb"],
            "source": "https://icar.org.in/"
        },
        "Hindi": {
            "description": "रस्ट पत्तियों पर नारंगी भूरे पुटुले बनाता है।",
            "symptoms": "नारंगी-भूरे धब्बे।",
            "treatment": "हेक्साकोनाज़ोल या मेंकोजेब का प्रयोग करें।",
            "prevention": "अधिक सिंचाई से बचें।",
            "pesticides": ["Hexaconazole", "Mancozeb"],
            "source": "https://icar.org.in/"
        },
        "Marathi": {
            "description": "रस्ट पानांवर नारिंगी-तपकिरी फोड तयार करतो.",
            "symptoms": "नारिंगी डाग.",
            "treatment": "हेक्साकोनॅझोल किंवा मॅन्कोझेब वापरा.",
            "prevention": "अधिक पाणी देणे टाळा.",
            "pesticides": ["Hexaconazole", "Mancozeb"],
            "source": "https://icar.org.in/"
        }
    },

    "Beans_Healthy": {
        "English": {
            "description": "Beans leaf is healthy.",
            "symptoms": "Green leaves, no spots.",
            "treatment": "No treatment required.",
            "prevention": "Maintain spacing and hygiene.",
            "pesticides": [],
            "source": ""
        },
        "Hindi": {
            "description": "राजमा की पत्ती स्वस्थ है।",
            "symptoms": "हरा पत्ता, कोई धब्बा नहीं।",
            "treatment": "कोई उपचार आवश्यक नहीं।",
            "prevention": "पौधों के बीच उचित दूरी रखें।",
            "pesticides": [],
            "source": ""
        },
        "Marathi": {
            "description": "शेंगाची पाने निरोगी आहेत.",
            "symptoms": "हिरवी पाने, कोणतेही डाग नाहीत.",
            "treatment": "उपचार आवश्यक नाही.",
            "prevention": "योग्य अंतर ठेवा.",
            "pesticides": [],
            "source": ""
        }
    },

    "Beans_Leaf_Spot": {
        "English": {
            "description": "Leaf spot causes brown or black spots on beans leaves.",
            "symptoms": "Brown or black irregular spots on leaves.",
            "treatment": "Apply Captan or Copper Oxychloride.",
            "prevention": "Remove infected leaves and maintain spacing.",
            "pesticides": ["Captan", "Copper Oxychloride"],
            "source": "https://icar.org.in/"
        },
        "Hindi": {
            "description": "लीफ स्पॉट पत्तियों पर भूरे/काले धब्बे बनाता है।",
            "symptoms": "भूरे/काले अनियमित धब्बे।",
            "treatment": "कैप्टन या कॉपर फफूंदी नाशक का प्रयोग करें।",
            "prevention": "संक्रमित पत्ते हटाएँ।",
            "pesticides": ["Captan", "Copper Oxychloride"],
            "source": "https://icar.org.in/"
        },
        "Marathi": {
            "description": "लीफ स्पॉट पानांवर तपकिरी किंवा काळे डाग करतो.",
            "symptoms": "तपकिरी किंवा काळे अनियमित डाग.",
            "treatment": "कॅप्टन किंवा कॉपर फंगिसाइड वापरा.",
            "prevention": "संक्रमित पाने काढा.",
            "pesticides": ["Captan", "Copper Oxychloride"],
            "source": "https://icar.org.in/"
        }
    }
}

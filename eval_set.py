EVAL_SET = [
    # answerable: the Act contains the answer
    {"question": "Which AI practices are prohibited?",
     "expected_pages": [51, 52, 53], "answerable": True},               # Article 5
    {"question": "What are the obligations of providers of high-risk AI systems?",
     "expected_pages": [62], "answerable": True},             # Article 16 (from your run)
    {"question": "What are the obligations of deployers of high-risk AI systems?",
     "expected_pages": [67, 68, 69], "answerable": True},             # Article 26 (from your run)
    {"question": "What is the definition of an AI system?",
     "expected_pages": [46], "answerable": True},               # Article 3
    {"question": "Do I have to tell users they are talking to a chatbot?",
     "expected_pages": [82], "answerable": True},               # Article 50
    {"question": "What are the penalties for violations?",
     "expected_pages": [115, 116], "answerable": True},               # Article 99
    {"question": "What is a regulatory sandbox?",
     "expected_pages": [49, 88, 89], "answerable": True},               # Article 3 and Article 57
    # not answerable: the Act does not contain the answer
    {"question": "What is the recipe for apple pie?",
     "expected_pages": [], "answerable": False},
    {"question": "How do I train a neural network?",
     "expected_pages": [], "answerable": False},
    {"question": "Which AI rules apply in the United States?",
     "expected_pages": [], "answerable": False},
]






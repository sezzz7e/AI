import csv

faq_data = []

# -----------------------------
# Helper Function
# -----------------------------
def add_questions(category, questions, answer):
    for question in questions:
        faq_data.append([category, question, answer])


# ====================================================
# ARTIFICIAL INTELLIGENCE
# ====================================================

ai_answer = (
    "Artificial Intelligence (AI) is a branch of computer science that enables "
    "machines to simulate human intelligence and perform tasks such as learning, "
    "reasoning, decision-making, problem-solving, and language understanding."
)

ai_questions = [

    "What is Artificial Intelligence?",
    "What is AI?",
    "Explain Artificial Intelligence.",
    "Explain AI.",
    "Define Artificial Intelligence.",
    "Define AI.",
    "AI meaning",
    "Artificial Intelligence meaning",
    "Tell me about AI.",
    "Tell me about Artificial Intelligence.",
    "Can you explain AI?",
    "Can you explain Artificial Intelligence?",
    "What does AI stand for?",
    "What is the full form of AI?",
    "What is meant by Artificial Intelligence?",
    "Describe Artificial Intelligence.",
    "Describe AI.",
    "Give the definition of AI.",
    "What is the purpose of AI?",
    "What is AI used for?"
]

add_questions("Artificial Intelligence", ai_questions, ai_answer)


# ====================================================
# APPLICATIONS OF AI
# ====================================================

application_answer = (
    "Artificial Intelligence is used in healthcare, education, banking, "
    "robotics, autonomous vehicles, cybersecurity, agriculture, "
    "e-commerce, customer support, and many other industries."
)

application_questions = [

    "Applications of AI",
    "Applications of Artificial Intelligence",
    "Where is AI used?",
    "Where is Artificial Intelligence used?",
    "Uses of AI",
    "Uses of Artificial Intelligence",
    "Real life applications of AI",
    "Examples of AI applications",
    "How is AI used?",
    "Industries using AI"
]

add_questions(
    "Artificial Intelligence",
    application_questions,
    application_answer
)


# ====================================================
# ADVANTAGES OF AI
# ====================================================

advantages_answer = (
    "Advantages of AI include automation, increased accuracy, faster "
    "decision-making, reduced human effort, improved productivity, "
    "24/7 availability, and better data analysis."
)

advantages_questions = [

    "Advantages of AI",
    "Benefits of AI",
    "Advantages of Artificial Intelligence",
    "Benefits of Artificial Intelligence",
    "Why is AI important?",
    "Why should we use AI?",
    "Why is Artificial Intelligence useful?",
    "Positive effects of AI",
    "Pros of AI",
    "AI advantages"

]

add_questions(
    "Artificial Intelligence",
    advantages_questions,
    advantages_answer
)


# ====================================================
# DISADVANTAGES OF AI
# ====================================================

disadvantages_answer = (
    "Disadvantages of AI include high development costs, job displacement, "
    "lack of human emotions, dependency on technology, privacy concerns, "
    "and ethical challenges."
)

disadvantages_questions = [

    "Disadvantages of AI",
    "Limitations of AI",
    "Cons of AI",
    "Negative effects of AI",
    "Drawbacks of Artificial Intelligence",
    "Problems with AI",
    "Challenges of AI",
    "AI disadvantages",
    "Weaknesses of AI",
    "Risks of AI"

]

add_questions(
    "Artificial Intelligence",
    disadvantages_questions,
    disadvantages_answer
)


# ====================================================
# TYPES OF AI
# ====================================================

types_answer = (
    "The main types of Artificial Intelligence are Narrow AI, General AI, "
    "and Super AI. Based on functionality, AI can also be categorized as "
    "Reactive Machines, Limited Memory, Theory of Mind, and Self-aware AI."
)

types_questions = [

    "Types of AI",
    "Types of Artificial Intelligence",
    "How many types of AI are there?",
    "Different types of AI",
    "AI categories",
    "Classification of AI",
    "Kinds of AI",
    "Explain types of AI",
    "AI classification",
    "Categories of Artificial Intelligence"

]

add_questions(
    "Artificial Intelligence",
    types_questions,
    types_answer
)
# ====================================================
# MACHINE LEARNING
# ====================================================

ml_answer = (
    "Machine Learning (ML) is a subset of Artificial Intelligence that "
    "enables computers to learn patterns from data and make predictions "
    "or decisions without being explicitly programmed."
)

ml_questions = [

    "What is Machine Learning?",
    "What is ML?",
    "Explain Machine Learning.",
    "Explain ML.",
    "Define Machine Learning.",
    "Define ML.",
    "ML meaning",
    "Machine Learning meaning",
    "Tell me about Machine Learning.",
    "Tell me about ML.",
    "Can you explain Machine Learning?",
    "Can you explain ML?",
    "What does ML stand for?",
    "What is the full form of ML?",
    "Describe Machine Learning.",
    "Describe ML.",
    "Machine Learning definition",
    "ML definition",
    "What is meant by Machine Learning?",
    "Introduction to Machine Learning"

]

add_questions("Machine Learning", ml_questions, ml_answer)


# ====================================================
# AI VS ML
# ====================================================

ai_ml_answer = (
    "Artificial Intelligence is the broader field that focuses on creating "
    "intelligent machines, while Machine Learning is a subset of AI that "
    "allows machines to learn from data without explicit programming."
)

ai_ml_questions = [

    "Difference between AI and ML",
    "AI vs ML",
    "AI versus ML",
    "Artificial Intelligence vs Machine Learning",
    "Compare AI and ML",
    "AI or ML",
    "Difference between Artificial Intelligence and Machine Learning",
    "How is AI different from ML?",
    "Is AI same as ML?",
    "AI compared to ML"

]

add_questions("Machine Learning", ai_ml_questions, ai_ml_answer)


# ====================================================
# SUPERVISED LEARNING
# ====================================================

supervised_answer = (
    "Supervised Learning is a Machine Learning approach where models are "
    "trained using labeled data. The algorithm learns from input-output "
    "pairs to make predictions on new data."
)

supervised_questions = [

    "What is Supervised Learning?",
    "Explain Supervised Learning.",
    "Define Supervised Learning.",
    "Supervised Learning meaning",
    "Types of Supervised Learning",
    "Examples of Supervised Learning",
    "Applications of Supervised Learning",
    "How does Supervised Learning work?",
    "Supervised Learning algorithm",
    "What is labeled data?"

]

add_questions(
    "Machine Learning",
    supervised_questions,
    supervised_answer
)


# ====================================================
# UNSUPERVISED LEARNING
# ====================================================

unsupervised_answer = (
    "Unsupervised Learning is a Machine Learning technique where models "
    "identify hidden patterns in unlabeled data without predefined outputs."
)

unsupervised_questions = [

    "What is Unsupervised Learning?",
    "Explain Unsupervised Learning.",
    "Define Unsupervised Learning.",
    "Unsupervised Learning meaning",
    "Examples of Unsupervised Learning",
    "Applications of Unsupervised Learning",
    "How does Unsupervised Learning work?",
    "Types of Unsupervised Learning",
    "What is unlabeled data?",
    "Unsupervised Learning algorithm"

]

add_questions(
    "Machine Learning",
    unsupervised_questions,
    unsupervised_answer
)


# ====================================================
# REINFORCEMENT LEARNING
# ====================================================

reinforcement_answer = (
    "Reinforcement Learning is a Machine Learning technique where an agent "
    "learns by interacting with an environment and receiving rewards or penalties."
)

reinforcement_questions = [

    "What is Reinforcement Learning?",
    "Explain Reinforcement Learning.",
    "Define Reinforcement Learning.",
    "RL meaning",
    "What is RL?",
    "Applications of Reinforcement Learning",
    "Examples of Reinforcement Learning",
    "How Reinforcement Learning works?",
    "Reward in Reinforcement Learning",
    "Agent in Reinforcement Learning"

]

add_questions(
    "Machine Learning",
    reinforcement_questions,
    reinforcement_answer
)


# ====================================================
# TRAINING / TESTING DATA
# ====================================================

dataset_answer = (
    "Training data is used to train a Machine Learning model, testing data "
    "is used to evaluate its performance, and validation data is used for "
    "model tuning."
)

dataset_questions = [

    "What is training data?",
    "What is testing data?",
    "What is validation data?",
    "Difference between training and testing data",
    "Training dataset",
    "Testing dataset",
    "Validation dataset",
    "Train test split",
    "Purpose of validation data",
    "Why split data?"

]

add_questions(
    "Machine Learning",
    dataset_questions,
    dataset_answer
)
# ====================================================
# DEEP LEARNING
# ====================================================

dl_answer = (
    "Deep Learning (DL) is a subset of Machine Learning that uses "
    "artificial neural networks with multiple hidden layers to learn "
    "complex patterns from large amounts of data."
)

dl_questions = [

    "What is Deep Learning?",
    "What is DL?",
    "Explain Deep Learning.",
    "Explain DL.",
    "Define Deep Learning.",
    "Define DL.",
    "Deep Learning meaning",
    "DL meaning",
    "Tell me about Deep Learning.",
    "Tell me about DL.",
    "Describe Deep Learning.",
    "Describe DL.",
    "What does DL stand for?",
    "Full form of DL",
    "Deep Learning definition",
    "Introduction to Deep Learning",
    "Deep Learning basics",
    "What is meant by Deep Learning?",
    "Can you explain Deep Learning?",
    "Deep Learning overview"

]

add_questions(
    "Deep Learning",
    dl_questions,
    dl_answer
)

# ====================================================
# MACHINE LEARNING VS DEEP LEARNING
# ====================================================

ml_dl_answer = (
    "Machine Learning is a subset of Artificial Intelligence that can use "
    "various algorithms to learn from data, while Deep Learning is a subset "
    "of Machine Learning that uses deep neural networks and usually requires "
    "larger datasets and higher computational power."
)

ml_dl_questions = [

    "Difference between ML and DL",
    "ML vs DL",
    "Machine Learning vs Deep Learning",
    "Deep Learning vs Machine Learning",
    "Compare ML and DL",
    "Difference between Machine Learning and Deep Learning",
    "Is ML same as DL?",
    "ML compared to DL",
    "AI ML DL difference",
    "Difference between AI ML and DL"

]

add_questions(
    "Deep Learning",
    ml_dl_questions,
    ml_dl_answer
)

# ====================================================
# NEURAL NETWORK
# ====================================================

nn_answer = (
    "A Neural Network is a computing model inspired by the human brain. "
    "It consists of interconnected neurons organized into input, hidden, "
    "and output layers for learning patterns from data."
)

nn_questions = [

    "What is Neural Network?",
    "What is NN?",
    "Explain Neural Network.",
    "Define Neural Network.",
    "Neural Network meaning",
    "NN meaning",
    "Artificial Neural Network",
    "ANN meaning",
    "What is ANN?",
    "Explain ANN.",
    "Applications of Neural Network",
    "Uses of Neural Network",
    "Neural Network definition",
    "Neural Network basics",
    "Describe Neural Network"

]

add_questions(
    "Deep Learning",
    nn_questions,
    nn_answer
)

# ====================================================
# CNN
# ====================================================

cnn_answer = (
    "Convolutional Neural Network (CNN) is a Deep Learning architecture "
    "mainly used for image classification, object detection, and computer vision."
)

cnn_questions = [

    "What is CNN?",
    "CNN meaning",
    "Full form of CNN",
    "Explain CNN",
    "Define CNN",
    "Convolutional Neural Network",
    "Uses of CNN",
    "Applications of CNN",
    "CNN in Computer Vision",
    "CNN definition"

]

add_questions(
    "Deep Learning",
    cnn_questions,
    cnn_answer
)

# ====================================================
# RNN
# ====================================================

rnn_answer = (
    "Recurrent Neural Network (RNN) is a Deep Learning architecture "
    "designed for sequential data such as text, speech, and time-series data."
)

rnn_questions = [

    "What is RNN?",
    "RNN meaning",
    "Full form of RNN",
    "Explain RNN",
    "Define RNN",
    "Recurrent Neural Network",
    "Applications of RNN",
    "Uses of RNN",
    "RNN definition",
    "RNN basics"

]

add_questions(
    "Deep Learning",
    rnn_questions,
    rnn_answer
)

# ====================================================
# LSTM
# ====================================================

lstm_answer = (
    "Long Short-Term Memory (LSTM) is a special type of Recurrent Neural "
    "Network that is capable of learning long-term dependencies in sequential data."
)

lstm_questions = [

    "What is LSTM?",
    "LSTM meaning",
    "Full form of LSTM",
    "Explain LSTM",
    "Define LSTM",
    "Long Short Term Memory",
    "Applications of LSTM",
    "Uses of LSTM",
    "LSTM definition",
    "Difference between RNN and LSTM"

]

add_questions(
    "Deep Learning",
    lstm_questions,
    lstm_answer
)
# ====================================================
# NATURAL LANGUAGE PROCESSING (NLP)
# ====================================================

nlp_answer = (
    "Natural Language Processing (NLP) is a branch of Artificial Intelligence "
    "that enables computers to understand, analyze, interpret, and generate "
    "human language."
)

nlp_questions = [

    "What is NLP?",
    "What is Natural Language Processing?",
    "Explain NLP.",
    "Explain Natural Language Processing.",
    "Define NLP.",
    "Define Natural Language Processing.",
    "NLP meaning",
    "Natural Language Processing meaning",
    "Tell me about NLP.",
    "Describe NLP.",
    "Applications of NLP",
    "Uses of NLP",
    "NLP definition",
    "NLP basics",
    "What does NLP stand for?",
    "Full form of NLP",
    "Introduction to NLP",
    "Can you explain NLP?",
    "Purpose of NLP",
    "Why is NLP important?"

]

add_questions(
    "Natural Language Processing",
    nlp_questions,
    nlp_answer
)

# ====================================================
# TOKENIZATION
# ====================================================

token_answer = (
    "Tokenization is the process of breaking text into smaller units called "
    "tokens such as words or sentences."
)

token_questions = [

    "What is Tokenization?",
    "Explain Tokenization.",
    "Define Tokenization.",
    "Tokenization meaning",
    "Why is Tokenization used?",
    "Applications of Tokenization",
    "Purpose of Tokenization",
    "Word Tokenization",
    "Sentence Tokenization",
    "Tokenization in NLP"

]

add_questions(
    "Natural Language Processing",
    token_questions,
    token_answer
)

# ====================================================
# STEMMING
# ====================================================

stem_answer = (
    "Stemming is a text preprocessing technique that removes suffixes from "
    "words to obtain their root form."
)

stem_questions = [

    "What is Stemming?",
    "Explain Stemming.",
    "Define Stemming.",
    "Stemming meaning",
    "Purpose of Stemming",
    "Uses of Stemming",
    "Examples of Stemming",
    "Why use Stemming?",
    "Stemming in NLP",
    "Difference between Stemming and Lemmatization"

]

add_questions(
    "Natural Language Processing",
    stem_questions,
    stem_answer
)

# ====================================================
# LEMMATIZATION
# ====================================================

lemma_answer = (
    "Lemmatization converts words into their dictionary base form called a lemma "
    "using vocabulary and grammar."
)

lemma_questions = [

    "What is Lemmatization?",
    "Explain Lemmatization.",
    "Define Lemmatization.",
    "Lemmatization meaning",
    "Uses of Lemmatization",
    "Examples of Lemmatization",
    "Purpose of Lemmatization",
    "Lemmatization in NLP",
    "Why use Lemmatization?",
    "Difference between Lemmatization and Stemming"

]

add_questions(
    "Natural Language Processing",
    lemma_questions,
    lemma_answer
)

# ====================================================
# STOP WORDS
# ====================================================

stop_answer = (
    "Stop words are commonly used words such as 'is', 'the', and 'and' that "
    "are usually removed during NLP preprocessing."
)

stop_questions = [

    "What are Stop Words?",
    "Explain Stop Words.",
    "Define Stop Words.",
    "Stop Words meaning",
    "Examples of Stop Words",
    "Purpose of Stop Words",
    "Why remove Stop Words?",
    "Stop Words in NLP",
    "Uses of Stop Words",
    "Importance of Stop Words"

]

add_questions(
    "Natural Language Processing",
    stop_questions,
    stop_answer
)

# ====================================================
# SENTIMENT ANALYSIS
# ====================================================

sentiment_answer = (
    "Sentiment Analysis is an NLP technique used to determine whether text "
    "expresses positive, negative, or neutral sentiment."
)

sentiment_questions = [

    "What is Sentiment Analysis?",
    "Explain Sentiment Analysis.",
    "Define Sentiment Analysis.",
    "Sentiment Analysis meaning",
    "Applications of Sentiment Analysis",
    "Uses of Sentiment Analysis",
    "Opinion Mining",
    "Customer Review Analysis",
    "Sentiment Analysis in NLP",
    "Purpose of Sentiment Analysis"

]

add_questions(
    "Natural Language Processing",
    sentiment_questions,
    sentiment_answer
)

# ====================================================
# NAMED ENTITY RECOGNITION
# ====================================================

ner_answer = (
    "Named Entity Recognition (NER) is an NLP technique that identifies "
    "entities such as names of people, organizations, locations, and dates."
)

ner_questions = [

    "What is NER?",
    "What is Named Entity Recognition?",
    "Explain NER.",
    "Define NER.",
    "NER meaning",
    "Named Entity Recognition meaning",
    "Applications of NER",
    "Uses of NER",
    "NER in NLP",
    "Purpose of NER"

]

add_questions(
    "Natural Language Processing",
    ner_questions,
    ner_answer
)
# ====================================================
# COMPUTER VISION
# ====================================================

cv_answer = (
    "Computer Vision (CV) is a branch of Artificial Intelligence that enables "
    "computers to understand, analyze, and interpret images and videos."
)

cv_questions = [

    "What is Computer Vision?",
    "What is CV?",
    "Explain Computer Vision.",
    "Explain CV.",
    "Define Computer Vision.",
    "Computer Vision meaning",
    "CV meaning",
    "Applications of Computer Vision",
    "Uses of Computer Vision",
    "Computer Vision definition",
    "What does CV stand for?",
    "Full form of CV",
    "Purpose of Computer Vision",
    "Importance of Computer Vision",
    "Introduction to Computer Vision"

]

add_questions(
    "Computer Vision",
    cv_questions,
    cv_answer
)

# ====================================================
# IMAGE CLASSIFICATION
# ====================================================

image_classification_answer = (
    "Image Classification is the process of assigning a label to an image "
    "based on its visual content."
)

image_classification_questions = [

    "What is Image Classification?",
    "Explain Image Classification.",
    "Define Image Classification.",
    "Applications of Image Classification",
    "Uses of Image Classification",
    "Image Classification meaning",
    "Image Classification in AI",
    "Image Classification examples",
    "Purpose of Image Classification",
    "How does Image Classification work?"

]

add_questions(
    "Computer Vision",
    image_classification_questions,
    image_classification_answer
)

# ====================================================
# OBJECT DETECTION
# ====================================================

object_detection_answer = (
    "Object Detection identifies and locates multiple objects within an "
    "image or video using bounding boxes."
)

object_detection_questions = [

    "What is Object Detection?",
    "Explain Object Detection.",
    "Define Object Detection.",
    "Applications of Object Detection",
    "Uses of Object Detection",
    "Object Detection meaning",
    "Object Detection examples",
    "Purpose of Object Detection",
    "Real-time Object Detection",
    "Object Detection in AI"

]

add_questions(
    "Computer Vision",
    object_detection_questions,
    object_detection_answer
)

# ====================================================
# IMAGE SEGMENTATION
# ====================================================

segmentation_answer = (
    "Image Segmentation divides an image into multiple meaningful regions "
    "to simplify image analysis."
)

segmentation_questions = [

    "What is Image Segmentation?",
    "Explain Image Segmentation.",
    "Define Image Segmentation.",
    "Image Segmentation meaning",
    "Semantic Segmentation",
    "Instance Segmentation",
    "Applications of Image Segmentation",
    "Purpose of Image Segmentation",
    "Uses of Image Segmentation",
    "Image Segmentation examples"

]

add_questions(
    "Computer Vision",
    segmentation_questions,
    segmentation_answer
)

# ====================================================
# FACE RECOGNITION
# ====================================================

face_answer = (
    "Face Recognition is a Computer Vision technique used to identify or "
    "verify individuals using facial features."
)

face_questions = [

    "What is Face Recognition?",
    "Explain Face Recognition.",
    "Define Face Recognition.",
    "Applications of Face Recognition",
    "Uses of Face Recognition",
    "Face Recognition meaning",
    "Face Recognition examples",
    "How does Face Recognition work?",
    "Face Recognition in AI",
    "Purpose of Face Recognition"

]

add_questions(
    "Computer Vision",
    face_questions,
    face_answer
)

# ====================================================
# OCR
# ====================================================

ocr_answer = (
    "Optical Character Recognition (OCR) is a technology that converts "
    "printed or handwritten text from images into editable digital text."
)

ocr_questions = [

    "What is OCR?",
    "Explain OCR.",
    "Define OCR.",
    "OCR meaning",
    "Full form of OCR",
    "Applications of OCR",
    "Uses of OCR",
    "OCR in AI",
    "OCR examples",
    "Purpose of OCR"

]

add_questions(
    "Computer Vision",
    ocr_questions,
    ocr_answer
)

# ====================================================
# YOLO
# ====================================================

yolo_answer = (
    "YOLO (You Only Look Once) is a real-time object detection algorithm "
    "known for its speed and accuracy."
)

yolo_questions = [

    "What is YOLO?",
    "Explain YOLO.",
    "Define YOLO.",
    "YOLO meaning",
    "Full form of YOLO",
    "Applications of YOLO",
    "YOLO object detection",
    "YOLO algorithm",
    "Uses of YOLO",
    "YOLO in Computer Vision"

]

add_questions(
    "Computer Vision",
    yolo_questions,
    yolo_answer
)
# ====================================================
# PYTHON
# ====================================================

python_answer = (
    "Python is a high-level, interpreted programming language widely used "
    "for Artificial Intelligence, Machine Learning, Data Science, Web Development, "
    "Automation, and Software Development because of its simple syntax and rich ecosystem."
)

python_questions = [

    "What is Python?",
    "Explain Python.",
    "Define Python.",
    "Python meaning",
    "Python definition",
    "Introduction to Python",
    "Why use Python?",
    "Why is Python popular?",
    "Applications of Python",
    "Uses of Python",
    "Python for AI",
    "Python for Machine Learning",
    "Advantages of Python",
    "Features of Python",
    "Why Python in AI?"

]

add_questions(
    "Python",
    python_questions,
    python_answer
)

# ====================================================
# NUMPY
# ====================================================

numpy_answer = (
    "NumPy is a Python library used for numerical computing. "
    "It provides fast multidimensional arrays and mathematical operations."
)

numpy_questions = [

    "What is NumPy?",
    "Explain NumPy.",
    "Define NumPy.",
    "NumPy meaning",
    "Applications of NumPy",
    "Uses of NumPy",
    "NumPy arrays",
    "NumPy in AI",
    "NumPy definition",
    "Why use NumPy?"

]

add_questions(
    "Python Libraries",
    numpy_questions,
    numpy_answer
)

# ====================================================
# PANDAS
# ====================================================

pandas_answer = (
    "Pandas is a Python library used for data analysis and manipulation. "
    "It provides powerful data structures like DataFrame and Series."
)

pandas_questions = [

    "What is Pandas?",
    "Explain Pandas.",
    "Define Pandas.",
    "Pandas meaning",
    "Uses of Pandas",
    "Applications of Pandas",
    "What is DataFrame?",
    "What is Series in Pandas?",
    "Pandas in Machine Learning",
    "Why use Pandas?"

]

add_questions(
    "Python Libraries",
    pandas_questions,
    pandas_answer
)

# ====================================================
# MATPLOTLIB
# ====================================================

matplotlib_answer = (
    "Matplotlib is a Python library used for creating graphs, charts, "
    "and data visualizations."
)

matplotlib_questions = [

    "What is Matplotlib?",
    "Explain Matplotlib.",
    "Define Matplotlib.",
    "Matplotlib meaning",
    "Uses of Matplotlib",
    "Applications of Matplotlib",
    "Graphs in Python",
    "Charts in Python",
    "Data visualization library",
    "Why use Matplotlib?"

]

add_questions(
    "Python Libraries",
    matplotlib_questions,
    matplotlib_answer
)

# ====================================================
# SCIKIT-LEARN
# ====================================================

sk_answer = (
    "Scikit-learn is a Python Machine Learning library that provides "
    "algorithms for classification, regression, clustering, preprocessing, "
    "and model evaluation."
)

sk_questions = [

    "What is Scikit-learn?",
    "What is sklearn?",
    "Explain Scikit-learn.",
    "Explain sklearn.",
    "Define Scikit-learn.",
    "Scikit-learn meaning",
    "sklearn meaning",
    "Applications of Scikit-learn",
    "Uses of Scikit-learn",
    "Machine Learning library in Python"

]

add_questions(
    "Python Libraries",
    sk_questions,
    sk_answer
)

# ====================================================
# TENSORFLOW
# ====================================================

tf_answer = (
    "TensorFlow is an open-source Deep Learning framework developed by Google "
    "for building and training Machine Learning models."
)

tf_questions = [

    "What is TensorFlow?",
    "What is TF?",
    "Explain TensorFlow.",
    "TensorFlow meaning",
    "Uses of TensorFlow",
    "Applications of TensorFlow",
    "TensorFlow framework",
    "Deep Learning framework",
    "Google TensorFlow",
    "Why use TensorFlow?"

]

add_questions(
    "Python Libraries",
    tf_questions,
    tf_answer
)

# ====================================================
# PYTORCH
# ====================================================

torch_answer = (
    "PyTorch is an open-source Deep Learning framework developed by Meta "
    "that is widely used in research and production AI systems."
)

torch_questions = [

    "What is PyTorch?",
    "Explain PyTorch.",
    "Define PyTorch.",
    "PyTorch meaning",
    "Applications of PyTorch",
    "Uses of PyTorch",
    "PyTorch framework",
    "Meta PyTorch",
    "Deep Learning with PyTorch",
    "Why use PyTorch?"

]

add_questions(
    "Python Libraries",
    torch_questions,
    torch_answer
)

# ====================================================
# KERAS
# ====================================================

keras_answer = (
    "Keras is a high-level Deep Learning API that runs on TensorFlow "
    "and simplifies building neural network models."
)

keras_questions = [

    "What is Keras?",
    "Explain Keras.",
    "Define Keras.",
    "Keras meaning",
    "Applications of Keras",
    "Uses of Keras",
    "TensorFlow Keras",
    "Keras API",
    "Deep Learning with Keras",
    "Why use Keras?"

]

add_questions(
    "Python Libraries",
    keras_questions,
    keras_answer
)

# ====================================================
# OPENCV
# ====================================================

opencv_answer = (
    "OpenCV is an open-source Computer Vision library used for image processing, "
    "video processing, face detection, object detection, and image analysis."
)

opencv_questions = [

    "What is OpenCV?",
    "Explain OpenCV.",
    "Define OpenCV.",
    "OpenCV meaning",
    "Applications of OpenCV",
    "Uses of OpenCV",
    "OpenCV in AI",
    "Computer Vision library",
    "Image processing library",
    "Why use OpenCV?"

]

add_questions(
    "Python Libraries",
    opencv_questions,
    opencv_answer
)
# ====================================================
# MACHINE LEARNING ALGORITHMS
# ====================================================

algorithms = [

{
"category":"Algorithms",
"answer":"K-Nearest Neighbors (KNN) is a supervised Machine Learning algorithm that classifies data based on the nearest data points.",
"questions":[
"What is KNN?",
"Explain KNN.",
"Define KNN.",
"KNN meaning",
"Full form of KNN",
"K Nearest Neighbors",
"Uses of KNN",
"Applications of KNN",
"KNN algorithm",
"How does KNN work?"
]
},

{
"category":"Algorithms",
"answer":"Decision Tree is a supervised learning algorithm that makes decisions using a tree-like structure of conditions.",
"questions":[
"What is Decision Tree?",
"Explain Decision Tree.",
"Decision Tree meaning",
"Decision Tree algorithm",
"Uses of Decision Tree",
"Applications of Decision Tree",
"Decision Tree in ML",
"Advantages of Decision Tree",
"Disadvantages of Decision Tree",
"How Decision Tree works?"
]
},

{
"category":"Algorithms",
"answer":"Random Forest is an ensemble learning algorithm that combines multiple Decision Trees to improve prediction accuracy and reduce overfitting.",
"questions":[
"What is Random Forest?",
"Explain Random Forest.",
"Random Forest meaning",
"Uses of Random Forest",
"Applications of Random Forest",
"Random Forest algorithm",
"Advantages of Random Forest",
"Disadvantages of Random Forest",
"Random Forest in ML",
"How Random Forest works?"
]
},

{
"category":"Algorithms",
"answer":"Support Vector Machine (SVM) is a supervised learning algorithm used for classification and regression by finding the optimal decision boundary.",
"questions":[
"What is SVM?",
"Explain SVM.",
"Support Vector Machine",
"SVM meaning",
"Full form of SVM",
"Applications of SVM",
"Uses of SVM",
"SVM algorithm",
"Advantages of SVM",
"How SVM works?"
]
},

{
"category":"Algorithms",
"answer":"Logistic Regression is a supervised Machine Learning algorithm used for binary classification problems.",
"questions":[
"What is Logistic Regression?",
"Explain Logistic Regression.",
"Logistic Regression meaning",
"Applications of Logistic Regression",
"Uses of Logistic Regression",
"Logistic Regression algorithm",
"Binary Classification",
"Why use Logistic Regression?",
"Logistic Regression in ML",
"Define Logistic Regression"
]
},

{
"category":"Algorithms",
"answer":"Linear Regression is a supervised learning algorithm used to predict continuous numerical values by fitting a straight line.",
"questions":[
"What is Linear Regression?",
"Explain Linear Regression.",
"Linear Regression meaning",
"Uses of Linear Regression",
"Applications of Linear Regression",
"Regression algorithm",
"Predict continuous values",
"Linear Regression in ML",
"Advantages of Linear Regression",
"Define Linear Regression"
]
},

{
"category":"Algorithms",
"answer":"Naive Bayes is a probabilistic Machine Learning algorithm based on Bayes' Theorem and assumes feature independence.",
"questions":[
"What is Naive Bayes?",
"Explain Naive Bayes.",
"Naive Bayes meaning",
"Applications of Naive Bayes",
"Uses of Naive Bayes",
"Bayes Theorem",
"Naive Bayes classifier",
"Naive Bayes algorithm",
"Advantages of Naive Bayes",
"Define Naive Bayes"
]
},

{
"category":"Algorithms",
"answer":"K-Means is an unsupervised Machine Learning algorithm used to group similar data points into clusters.",
"questions":[
"What is K Means?",
"What is K-Means?",
"Explain K Means.",
"K Means clustering",
"K Means meaning",
"Applications of K Means",
"Uses of K Means",
"K Means algorithm",
"Clustering algorithm",
"How K Means works?"
]
},

{
"category":"Algorithms",
"answer":"DBSCAN is a density-based clustering algorithm capable of identifying clusters with arbitrary shapes and detecting noise.",
"questions":[
"What is DBSCAN?",
"Explain DBSCAN.",
"DBSCAN meaning",
"Density based clustering",
"Applications of DBSCAN",
"Uses of DBSCAN",
"DBSCAN algorithm",
"Advantages of DBSCAN",
"DBSCAN clustering",
"How DBSCAN works?"
]
}

]

for item in algorithms:
    add_questions(
        item["category"],
        item["questions"],
        item["answer"]
    )
# ====================================================
# MODEL EVALUATION
# ====================================================

metrics = [

("Accuracy",
"Accuracy is the percentage of correctly predicted observations out of all observations.",
[
"What is Accuracy?",
"Explain Accuracy.",
"Accuracy meaning",
"Accuracy formula",
"Model Accuracy",
"Accuracy in Machine Learning",
"How Accuracy is calculated?",
"Accuracy metric",
"Define Accuracy",
"Importance of Accuracy"
]),

("Precision",
"Precision measures how many predicted positive instances are actually positive.",
[
"What is Precision?",
"Explain Precision.",
"Precision meaning",
"Precision formula",
"Importance of Precision",
"Precision in ML",
"Classification Precision",
"Model Precision",
"Define Precision",
"Precision metric"
]),

("Recall",
"Recall measures how many actual positive instances are correctly identified.",
[
"What is Recall?",
"Explain Recall.",
"Recall meaning",
"Recall formula",
"Sensitivity in ML",
"Importance of Recall",
"Recall metric",
"Classification Recall",
"Define Recall",
"Recall in Machine Learning"
]),

("F1 Score",
"F1 Score is the harmonic mean of Precision and Recall.",
[
"What is F1 Score?",
"Explain F1 Score.",
"F1 Score meaning",
"F1 formula",
"Importance of F1 Score",
"F1 metric",
"Define F1 Score",
"Machine Learning F1",
"Classification F1",
"F1 evaluation"
]),

("Confusion Matrix",
"A Confusion Matrix summarizes True Positives, False Positives, True Negatives and False Negatives.",
[
"What is Confusion Matrix?",
"Explain Confusion Matrix.",
"Confusion Matrix meaning",
"TP FP TN FN",
"True Positive",
"False Positive",
"False Negative",
"True Negative",
"Confusion Matrix in ML",
"Classification Matrix"
])

]

for category, answer, questions in metrics:
    add_questions(category, questions, answer)
# ====================================================
# DATA PREPROCESSING
# ====================================================

preprocessing = [

("Overfitting",
"Overfitting occurs when a model learns the training data too well, including noise, causing poor performance on unseen data."),

("Underfitting",
"Underfitting occurs when a model is too simple to capture the underlying patterns in data."),

("Cross Validation",
"Cross Validation is a technique for evaluating model performance by splitting data into multiple folds."),

("Feature Engineering",
"Feature Engineering is the process of creating or selecting useful features that improve model performance."),

("Feature Scaling",
"Feature Scaling standardizes numerical values so all features contribute equally during training."),

("Normalization",
"Normalization rescales feature values into a fixed range, usually between 0 and 1."),

("Standardization",
"Standardization transforms data so it has a mean of 0 and a standard deviation of 1.")
]

for topic, answer in preprocessing:

    add_questions(

        "Data Preprocessing",

        [

        f"What is {topic}?",
        f"Explain {topic}.",
        f"Define {topic}.",
        f"{topic} meaning",
        f"Applications of {topic}",
        f"Importance of {topic}",
        f"Why use {topic}?",
        f"{topic} in Machine Learning",
        f"{topic} examples",
        f"Uses of {topic}"

        ],

        answer
    )
            
# ====================================================
# WRITE CSV
# ====================================================

with open("faq.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Category",
        "Question",
        "Answer"
    ])

    writer.writerows(faq_data)


print("-----------------------------------")
print("Dataset Generated Successfully!")
print("-----------------------------------")
print(f"Total FAQs : {len(faq_data)}")
print("Saved as : faq.csv")

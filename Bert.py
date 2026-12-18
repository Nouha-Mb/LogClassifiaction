from sentence_transformers import SentenceTransformer
import joblib
transformer_model= SentenceTransformer("all-MiniLM-L6-v2")
classifier_model=joblib.load('models/log_classification.joblib')
def classify_with_bert(log_message):
    message_emb=transformer_model.encode(log_message)
    prob_true = classifier_model.predict_proba([message_emb])[0]
    if max(prob_true) <0.5:
        return "unclassified"
    predict_classes=classifier_model.predict([message_emb])[0]

    return predict_classes
if __name__=='__main__':
    log_message=[
        "alpha.osapi_compute.wsgi.server - 12.10.11.1 - API returned 404 not found error",
        "GET /v2/3454/servers/detail HTTP/1.1 RCODE   404 len: 1583 time: 0.1878400",
        "System crashed due to drivers errors when restarting the server",
        "Hey bro, chill ya!",
        "Multiple login failures occurred on user 6454 account",
        "Server A790 was restarted unexpectedly during the process of data transfer"
        ]
    for log in log_message:
        label=classify_with_bert(log)
        print(log,"-->",label)


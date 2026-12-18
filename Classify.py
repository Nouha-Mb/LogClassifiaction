import pandas as pd
from Regex import classify_with_regx
from Llm import classify_with_llm
from Bert import classify_with_bert

def classify_log(source,log):
    if source =='LegacyCRM':
        label=classify_with_llm(log)
    else:
        label = classify_with_regx(log)
        if label is None:
            label=classify_with_bert(log)
    return label

def classify(logs):
    labels=[]
    for source , log in logs:
        label=classify_log(source,log)
        labels.append(label)
    return labels
def classify_csv(input_file):
    df=pd.read_csv(input_file)
    df["target_label"]=classify(list(zip(df["source"],df["log_message"])))
    output_file="output.csv"
    df.to_csv(output_file,index=False)


if __name__=="__main__":
    classify_csv("ressource/test.csv")




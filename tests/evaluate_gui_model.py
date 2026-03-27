import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score


y_hat = pd.read_csv('./data/X-predictions.csv', sep=',', header=0)['Prediction']
y_true = pd.read_csv('./data/y.csv', header=0)['Dangerous']

print(f'Accuracy:\t{round(accuracy_score(y_true=y_true, y_pred=y_hat) * 100, 2)}%'.expandtabs(8))
print(f'Precision:\t{round(precision_score(y_true=y_true, y_pred=y_hat) * 100, 2)}%'.expandtabs(8))
print(f'Recall:\t\t{round(recall_score(y_true=y_true, y_pred=y_hat) * 100, 2)}%'.expandtabs(8))
print(f'F1:\t\t{round(f1_score(y_true=y_true, y_pred=y_hat) * 100, 2)}%'.expandtabs(8))
print(f'ROC-AUC:\t{round(roc_auc_score(y_true=y_true, y_score=y_hat) * 100, 2)}%'.expandtabs(8))

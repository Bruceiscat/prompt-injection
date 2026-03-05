from transformers import DistilBertTokenizer, DistilBertForSequenceClassification

tokenizer = DistilBertTokenizer.from_pretrained('distilbert-base-uncased')
model = DistilBertForSequenceClassification.from_pretrained('distilbert-base-uncased', num_labels=2)

#Sort
x_train_tokens = tokenizer(list(X_Train),padding = True,
                              max_length = 216,
                              truncation = True,
                            return_tensors='pt')
x_test_tokens = tokenizer(list(X_test),padding=True,truncation=True,
                          max_length=216,
                          return_tensors='pt')

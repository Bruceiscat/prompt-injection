from transformers import DistilBertTokenizer, DistilBertForSequenceClassification
from data import X_train, X_test, y_train, y_test
tokenizer = DistilBertTokenizer.from_pretrained('distilbert-base-uncased')
model = DistilBertForSequenceClassification.from_pretrained('distilbert-base-uncased', num_labels=2)
from torch.optim import AdamW
from torch.utils.data import DataLoader, TensorDataset
from sklearn.metrics import classification_report
import torch
#Tokeinze break it up into chunks
x_train_tokens = tokenizer(list(X_train),padding = True,
                              max_length = 216,
                              truncation = True,
                            return_tensors='pt')
x_test_tokens = tokenizer(list(X_test),padding=True,truncation=True,
                          max_length=216,
                          return_tensors='pt')

#Label
y_train_encoded = y_train.map({'Phishing Email': 1, 'Safe Email': 0})
y_test_encoded = y_test.map({'Phishing Email': 1, 'Safe Email': 0})
#encoding our values and loading our data
optimizer = AdamW(model.parameters(), lr=2e-5)
train_dataset = TensorDataset(
    x_train_tokens['input_ids'],
    x_train_tokens['attention_mask'],torch.tensor(y_train_encoded.values,dtype=torch.long))

test_dataset = TensorDataset(
    x_test_tokens['input_ids'],
    x_test_tokens['attention_mask'],torch.tensor(y_test_encoded.values,dtype=torch.long))

train_dataloader = DataLoader(
    train_dataset,
    batch_size=16,
    shuffle=True
)
test_dataloader = DataLoader(
    test_dataset,
    batch_size=16,
    shuffle=False
)
#Training loop
epochs  = 3
for epoch in range(epochs):
    model.train()

    for batch in train_dataloader:
        input_ids, attention_mask, labels = batch

        optimizer.zero_grad()
        outputs = model(input_ids=input_ids,
                    attention_mask=attention_mask,
                    labels=labels)
        loss = outputs.loss

        loss.backward()
        optimizer.step()

    print(f"Epoch {epoch + 1} complete")
#Evaluate
all_preds = []
all_labels = []

model.eval()
with torch.no_grad():
    for batch in test_dataloader:
        input_ids, attention_mask, labels = batch
        outputs = model(input_ids=input_ids, attention_mask=attention_mask)
        predictions = torch.argmax(outputs.logits, dim=1)
        all_preds.extend(predictions.numpy())
        all_labels.extend(labels.numpy())

print(classification_report(all_labels, all_preds))

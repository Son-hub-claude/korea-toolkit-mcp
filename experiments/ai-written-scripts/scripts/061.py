# packages: transformers torch accelerate
# task: fine-tune a tiny classifier with Trainer
import torch
from torch.utils.data import Dataset
from transformers import BertConfig, BertForSequenceClassification, Trainer, TrainingArguments


class RandomDataset(Dataset):
    def __init__(self, n):
        g = torch.Generator().manual_seed(n)
        self.x = torch.randint(0, 100, (n, 16), generator=g)
        self.y = (self.x.sum(dim=1) % 2).long()

    def __len__(self):
        return len(self.x)

    def __getitem__(self, i):
        return {"input_ids": self.x[i], "attention_mask": torch.ones(16, dtype=torch.long), "labels": self.y[i]}


config = BertConfig(vocab_size=100, hidden_size=32, num_hidden_layers=2, num_attention_heads=2,
                    intermediate_size=64, num_labels=2)
model = BertForSequenceClassification(config)


def compute_metrics(eval_pred):
    logits, labels = eval_pred
    return {"accuracy": float((logits.argmax(-1) == labels).mean())}


args = TrainingArguments(output_dir="out", num_train_epochs=2, per_device_train_batch_size=8,
                         per_device_eval_batch_size=8, learning_rate=1e-3, eval_strategy="epoch",
                         save_strategy="no", logging_steps=5, report_to="none", use_cpu=True)
trainer = Trainer(model=model, args=args, train_dataset=RandomDataset(64),
                  eval_dataset=RandomDataset(32), compute_metrics=compute_metrics)
result = trainer.train()
print("train loss:", result.training_loss)
print(trainer.evaluate())
preds = trainer.predict(RandomDataset(8))
print(preds.predictions.argmax(-1))

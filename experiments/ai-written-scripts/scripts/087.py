# packages: torchvision torch pillow
# task: image transforms and a CNN with torchvision
import torch
from torch import nn
from torch.utils.data import DataLoader
from torchvision import datasets, models
from torchvision.transforms import v2
from torchvision.utils import make_grid, save_image

torch.manual_seed(0)
transform = v2.Compose([
    v2.ToImage(),
    v2.RandomHorizontalFlip(),
    v2.RandomResizedCrop(64, antialias=True),
    v2.ToDtype(torch.float32, scale=True),
    v2.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])
data = datasets.FakeData(size=32, image_size=(3, 80, 80), num_classes=4, transform=transform)
loader = DataLoader(data, batch_size=8, shuffle=True)

model = models.resnet18(weights=None)
model.fc = nn.Linear(model.fc.in_features, 4)
optimizer = torch.optim.SGD(model.parameters(), lr=0.01, momentum=0.9)
criterion = nn.CrossEntropyLoss()

model.train()
for images, labels in loader:
    optimizer.zero_grad()
    loss = criterion(model(images), labels)
    loss.backward()
    optimizer.step()
    print("loss", round(loss.item(), 3))

images, _ = next(iter(loader))
grid = make_grid(images, nrow=4, normalize=True)
save_image(grid, "grid.png")
model.eval()
with torch.no_grad():
    print(model(images).argmax(1).tolist())

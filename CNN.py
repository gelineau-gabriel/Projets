import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

transform = transforms.ToTensor()

train_dataset = datasets.MNIST(
    "./data",
    train=True,
    transform=transform,
    download=True
)

test_dataset = datasets.MNIST(
    "./data",
    train=False,
    transform=transform,
    download=True
)

train_loader = DataLoader(train_dataset,batch_size=64, shuffle=True)

test_loader = DataLoader(test_dataset,batch_size=64, shuffle=False)

class MonCNN(nn.Module):
    def __init__(self):
        super(MonCNN, self).__init__()
        self.conv1 = nn.Conv2d(1, 16, kernel_size=3)
        self.relu1 = nn.ReLU()
        self.mp1=nn.MaxPool2d(kernel_size=2)
        self.conv2 = nn.Conv2d(16, 32, kernel_size=3)
        self.relu2 = nn.ReLU()
        self.mp2 = nn.MaxPool2d(kernel_size=2)
        self.flatten = nn.Flatten()
        self.fc1 = nn.Linear(32*5*5, 10)

    def forward(self, x):
        x = self.relu1(self.conv1(x))
        x = self.mp1(x)
        x = self.relu2(self.conv2(x))
        x = self.flatten(self.mp2(x))
        x = self.fc1(x)
        return x

model=MonCNN()

#Loss
loss_fn = nn.CrossEntropyLoss()

#Optimizer
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

for epoch in range(20):
    model.train()
    for batch_x,batch_y in train_loader:
        prediction = model(batch_x)

        loss = loss_fn(prediction, batch_y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

    #Test
    model.eval()
    correct = 0
    total = 0
    with torch.no_grad():
        for batch_x,batch_y in test_loader:
            prediction = model(batch_x)
            prediction_chiffre = torch.argmax(prediction, dim=1)

            correct += (prediction_chiffre == batch_y).sum().item()
            total += batch_y.size(0)
    accuracy = correct / total
    print(f"Epoch {epoch} | Accuracy {accuracy:.2%}")

torch.save(model.state_dict(), "mnist_model.pth")
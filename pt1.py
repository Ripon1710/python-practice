import torch

a = torch.tensor([1, 2, 3])
b = torch.tensor([10, 20, 30])
print(a)
print(a.shape)

print(a +b)
print(a * b)

m = torch.tensor([[1, 2], [3, 4]])
print(m.shape)

n = torch.tensor([[5, 6], [7, 8]])
print(m @ n)